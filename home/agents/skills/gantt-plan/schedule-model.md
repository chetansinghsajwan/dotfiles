# Schedule Model

Shared by the Excel and HTML plans.

## 1. Structure

1. **Phases and tasks:** a plan is a list of phases, each with tasks. A phase has a fixed number of working days; a task has its own days, an owner and a phase day (the day inside the phase it starts on, 1 = first).
2. **Types:** each phase is a User Story and each task a Task in an Agile work-tracker mapping (for example Azure DevOps). Epics and Features sit above the plan.
3. **Optional phases:** a phase can be switched On or Off, with its days as an input. Off means zero days: no bar, no dates, no cost. State on the plan why each is Off by default.
4. **Task activity:** one of Requirements, Design, Development, Testing, Deployment, Documentation.

## 2. Scheduling (working days)

1. **Units:** 1 week = 5 working days. Weekends are skipped. Public holidays are not applied unless the plan says so; they are shown as availability instead.
2. **Chain:** a phase starts the day after the previous phase ends and ends at start + days - 1. A zero-day phase carries the previous end forward and shows no dates.
3. **Parallel phase:** a phase that runs inside another takes that phase's start and does not advance the chain (for example set-up work inside the first phase).
4. **Tasks:** a task starts at phase start + phase day - 1 and ends at start + max(1, ROUNDUP(days)) - 1, so part-day tasks still show one day. Tasks of different owners run in parallel inside a phase.
5. **Overrun:** flag a task that runs past the end of its phase (red days cell). Back-to-back scheduling runs longer than headline totals that imply overlap; say so.
6. **Dates:** one start date input; every date is the working-day number mapped through it. Leave never moves dates.
7. **Short tasks:** a task of hours is a fraction of its owner's day (1 hour at 6 hours a day is 1/6). It still takes one day on the timeline, and its estimate shows the hours.
8. **Dependencies** (an entity option, see `excel.md`; a task has one predecessor, so to need two, chain them: A, then B, then the task): a task starts at the later of its own phase day and the day its predecessor ends; a predecessor that takes under a day lets the dependant start the same day, after it, otherwise the next working day. A phase starts the day after its predecessor phase ends, which is the previous phase unless another is named. A phase named after an earlier phase runs beside the ones between (Refactoring after PROD Release runs beside Buffer). The plan's end is the latest end of any phase, not the last phase in the chain.
9. **Same-day overlaps:** short tasks that follow each other on one day for one owner (an hour of update, then a refresh) show as overlaps; that is by design. Two long tasks of one owner that overlap are not. Several hours of short tasks before a full-day task on the same day (a copy and a refresh before the first QA day) overload the person: say so, and give the cost of an extra day.
10. **A task cannot straddle a holiday:** the working-day count has no gap, so a task spanning a holiday holds that away day. A short phase with a holiday inside has one usable day fewer.

## 3. Bars and timeline

1. **Columns:** one per working day, Monday to Friday only. Weekends are never shown. A public holiday keeps its column and is marked, so the date row has no gaps. A bar fills the columns from the task's start day to its end day.
2. **Header:** three rows, top to bottom: the week number relative to the plan (Week 1 is the week of the start date, counting from 1), the weekday in three letters (Mon, Tue, Wed, Thu, Fri), then the date (the day of the month, with the month added on the first column and on the first working day of each month).
3. **Week boxes and day lines:** every week is drawn as a box: a darker line before its first day and after its last, a line above the top row and one under the last plan row. The three header rows also have horizontal lines between them. A light line separates the days on the weekday and date header rows (not on the week-number row, where the text runs across the week, nor on the availability row or empty plan cells). On the plan rows the day lines are only inside a bar: a white line between the days a task or phase covers. Cells outside a bar have no day lines; the week box edges show everywhere.
   **Holiday column:** a public holiday is off for everyone, so its plan column is highlighted, starting at the first plan row; the three header rows (week, weekday, date) are not highlighted. The availability row keeps its H mark. The holiday has one colour everywhere in the daily timeline: the legend swatch, the H mark in the availability row and the plan column. The plan column draws its cell lines in that colour too, so it reads as one band like the header cells. The highlight sits above the bars, so a phase bar shows a gap on the holiday.
4. **Colour by phase type:** discovery, build, test, release, buffer. Phase bars are the strong tint; task bars a lighter tile with the owner's two-letter initials in a darker shade of the same colour. The member's initials (their name) show only in the first cell of the continuous bar, never repeated on the other days it covers; the formula returns the initials only when the column is the task's first day, and an empty string elsewhere.
5. **Half-week slots (older plans):** a plan finalised before this rule keeps two slots per week (working days 1-3 and 4-5) with the header `Week N` over a date range; slot k covers days `a = 5*INT(k/2)+1+3*MOD(k,2)` to `b = 5*INT(k/2)+3+2*MOD(k,2)`. New plans use the daily timeline; a finalised plan keeps its layout unless the user asks for the change.
6. **Same rows in the HTML plan.**

## 4. People and availability

1. **Resources:** name, role, reliance, allocation, hours per day, initials, and the dates they join and leave the plan. Estimate (h) = days x the owner's hours per day; unowned rows use a full day.
2. **Allocation and training:** a person has no tasks outside their window. Onboarding and training is a phase or task owned by the trainee, with the trainer's time a task owned by the trainer, and reduced hours for the trainee afterwards.
3. **Availability marks:** public holiday, personal leave and work from home are separate marks. Holiday and leave count as away; work from home is information only.
4. **Strip:** one row per person above the timeline header, showing a mark on a soft fill: a pale tint of the mark's colour with bold dark text of the same hue, never a hard, vibrant solid. Holiday, leave and work from home get a pale amber, rose and blue. They stay distinct from each other and from the task bars by hue, not by strength. (Older weekly plans use solid fills with white text.) The clash outline is a muted red, not a vivid one. Neighbouring marks (L next to L) are separated by the same white line as the days of a bar, with the dark week edge kept on the outer side of a week's first and last day. The mark is the single letter H, L or W in the daily timeline (upright, not italic); older weekly plans show HOL, LEAVE or WFH in italics.
5. **Clash:** a thin red outline on a task's cells where its owner is on holiday or leave during the task. Work from home is not a clash.
6. **Away days inside a task:** the chain counts working days only, so leave and holidays do not move dates by themselves. To plan around them, either extend (add one day to the task that holds each lost day, and to its phase when it has no spare day) or work around (move the task to someone who is available). Say which was used for each, and list the changed hours; a task moved to the lead shows fewer hours because the lead has fewer hours a day.
7. **Source of leave and holidays:** the source the user names wins (a team leave tracker beats an earlier plan's values); read it, do not retype it. Check that its holiday list covers the plan's year, say which holidays are applied, and say which were left out. A person who is not on the source has no leave recorded, which is not the same as no leave: say so. The source can change during a session: note its last-saved time, re-read it before reporting, and compare every cell of every resource over the whole window (a grid of the plan's days, not remembered dates). A holiday after the plan's end but inside the leave grid is still entered. What the user states that the source lacks wins; say that the source needs the entry.
8. **Method for working around away days (no days added):**
   - A public holiday inside a fixed-length phase removes a day for everyone, so the phase has fewer working days than its length. Count each person's capacity in contiguous blocks between away days: a task needs one block as long as itself.
   - Keep an owner's tasks apart (no overlap), keep dependency order (a build after its inputs, a write-off after billed), and keep logic-heavy tasks with the lead or the senior engineer.
   - Try in order: move the task earlier or later inside its phase; swap owners; split a task into parts that run in parallel (dimensions and facts) when no single block is long enough; then, last, extend. A hard end date rules extending out, so more owner changes are the price.
   - For a larger phase, search the combinations (owner and start day for every task, minimising owner changes and moved starts) instead of trying by hand; it also proves when no fit exists without adding days.
   - Record every owner change, the hours change (a task moved to the lead shows fewer hours) and any task that now sits with someone less experienced as a review risk; ask the user to confirm those.
9. **Legend** for the three marks sits beside the title (Excel) or in the controls card (HTML).

## 5. Overview inputs

1. **Boxes:** Start, End, working days and weeks, plus boxes for any other key fact (for example the source systems), so the key facts are easy to see.
2. **Inputs:** start date, hours per day, allocation, the optional-phase switches and days.
3. **Legend:** a block listing every style a reader meets: input cells (yellow, blue text), calculated cells, the phase colours and which phases use each, the task bar, the sub task row, the H, L and W marks, the clash outline and the red Days cell. Add a line when a style is added.
4. **Assumptions:** global assumptions as plain sentences, and per-row assumptions and comments on the plan. A pre-start step (set-up before day 1) is a note on the Overview, not a phase, because it ends before the start date.

## 6. Versions

A plan has a version and a change history (the Changes sheet in Excel, a Changes tab in HTML). Each change records version, date, area, what, why and the effect on end date and hours.

## 7. Moving the plan to a work tracker

The plan maps to work items one-to-one (phase to story, task to task) with dates, estimates, story points, owners, tags and predecessor links. Keep the plan fields complete so the move needs no extra input.
