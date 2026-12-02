--  Implements a solution for the 2026 Advent of Code, Day 2.
--
--  Usage: $ aoc_2026_2 < input.txt
--
--  Day two of the Advent of Code asks us to read in waypoints on a
--  map and compute the distance traveled along those waypoints. Then it
--  asks us to rearrange the waypoints so that at each waypoint the most
--  expensive remaining waypoint will be selected.
--
--  Ported from aoc_2026_2.py.

pragma Ada_2022;

with Ada.Characters.Handling;
with Ada.Command_Line;
with Ada.IO_Exceptions;
with Ada.Strings.Fixed;
with Ada.Strings.Maps;
with Ada.Text_IO;

procedure Aoc_2026_2 is

   use Ada.Text_IO;

   --  Used to signal malformed input.
   Malformed_Input : exception;

   type Waypoint is (R, O, Y, G, B, V);

   type Route is array (Positive range <>) of Waypoint;

   type Cost is range 0 .. 2**63 - 1;

   type Distance is range 1 .. 6;

   --  There's undoubtedly a more mathematically elegant way to
   --  represent distances than a set of adjacency lists, but
   --  adjacency lists are simple to understand and fairly
   --  efficient.
   --
   --  (Technically this is a distance table, not a set of adjacency
   --  lists, but that's small potatoes.)
   Adjacencies : constant array (Waypoint, Waypoint) of Distance :=
     [R => [R => 6, O => 1, Y => 2, G => 3, B => 4, V => 5],
      O => [R => 5, O => 6, Y => 1, G => 2, B => 3, V => 4],
      Y => [R => 4, O => 5, Y => 6, G => 1, B => 2, V => 3],
      G => [R => 3, O => 4, Y => 5, G => 6, B => 1, V => 2],
      B => [R => 2, O => 3, Y => 4, G => 5, B => 6, V => 1],
      V => [R => 1, O => 2, Y => 3, G => 4, B => 5, V => 6]];

   --  Converts a character to a waypoint, raising Malformed_Input
   --  if it isn't one of "roygbv".
   function To_Waypoint (C : Character) return Waypoint is
     (case C is
        when 'r' => R,
        when 'o' => O,
        when 'y' => Y,
        when 'g' => G,
        when 'b' => B,
        when 'v' => V,
        when others => raise Malformed_Input);

   function To_Route (S : String) return Route is
      Result : Route (1 .. S'Length);
   begin
      for I in Result'Range loop
         Result (I) := To_Waypoint (S (S'First + I - 1));
      end loop;
      return Result;
   end To_Route;

   --  Given a route, compute its cost.
   function Find_Cost_For_Route (Path : Route) return Cost is
      Accumulator : Cost     := 0;
      State       : Waypoint := R;
   begin
      for Point of Path loop
         Accumulator := @ + Cost (Adjacencies (State, Point));
         State := Point;
      end loop;
      return Accumulator;
   end Find_Cost_For_Route;

   --  Given a route, pessimize it according to a greedy algorithm.
   --  The route returned is guaranteed to be pessimal, at least as
   --  applied to this specific set of adjacencies.
   function Pessimize_Route (Path : Route) return Route is
      Counts    : array (Waypoint) of Natural := [others => 0];
      --  Waypoints in order of first appearance. Ties between equally
      --  distant waypoints go to whichever appeared first, matching the
      --  insertion-order iteration of the Python dict.
      Order     : array (1 .. Waypoint'Range_Length) of Waypoint;
      Seen      : Natural  := 0;
      State     : Waypoint := R;
      New_Route : Route (Path'Range);

      function Find_Pessimal (From : Waypoint) return Waypoint is
         Best_Distance : Natural  := 0;
         Best          : Waypoint := R;
      begin
         for Candidate of Order (1 .. Seen) loop
            if Counts (Candidate) > 0
              and then Natural (Adjacencies (From, Candidate)) > Best_Distance
            then
               Best_Distance := Natural (Adjacencies (From, Candidate));
               Best := Candidate;
            end if;
         end loop;
         Counts (Best) := @ - 1;
         return Best;
      end Find_Pessimal;

   begin
      for Point of Path loop
         if Counts (Point) = 0 then
            Seen := @ + 1;
            Order (Seen) := Point;
         end if;
         Counts (Point) := @ + 1;
      end loop;
      for Slot of New_Route loop
         State := Find_Pessimal (State);
         Slot := State;
      end loop;
      return New_Route;
   end Pessimize_Route;

   --  Python's str.strip() with no arguments strips all whitespace.
   Whitespace : constant Ada.Strings.Maps.Character_Set :=
     Ada.Strings.Maps.To_Set
       (" " & ASCII.HT & ASCII.LF & ASCII.VT & ASCII.FF & ASCII.CR);

   procedure Fail (Message : String) is
   begin
      Put_Line (Standard_Error, Message);
      Ada.Command_Line.Set_Exit_Status (Ada.Command_Line.Failure);
   end Fail;

begin
   declare
      Line  : constant String :=
        Ada.Characters.Handling.To_Lower
          (Ada.Strings.Fixed.Trim (Get_Line, Whitespace, Whitespace));
      Input : constant Route := To_Route (Line);
      Pessimized : constant Route := Pessimize_Route (Input);
   begin
      Put_Line ("Current cost:    " & Find_Cost_For_Route (Input)'Image);
      Put_Line ("Pessimized cost: " & Find_Cost_For_Route (Pessimized)'Image);
   end;
exception
   when Ada.IO_Exceptions.End_Error =>
      Fail ("no input -- aborting");
   when Malformed_Input =>
      Fail ("bad input -- aborting");
end Aoc_2026_2;
