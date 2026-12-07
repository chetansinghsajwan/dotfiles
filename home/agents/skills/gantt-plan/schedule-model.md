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

## 3. Bars

1. **Slots:** two per week, working days 1-3 and 4-5. Slot k covers days `a = 5*INT(k/2)+1+3*MOD(k,2)` to `b = 5*INT(k/2)+3+2*MOD(k,2)`. A bar shows where `a <= end` and `b >= start`.
2. **Colour by phase type:** discovery, build, test, release, buffer. Phase bars are the strong tint; task bars a lighter tile with the owner's two-letter initials in a darker shade of the same colour.
3. **Header:** week number with its date range above it. No month row. The HTML plan uses the same rows.

## 4. People and availability

1. **Resources:** name, role, reliance, allocation, hours per day, initials, and the dates they join and leave the plan. Estimate (h) = days x the owner's hours per day; unowned rows use a full day.
2. **Allocation and training:** a person has no tasks outside their window. Onboarding and training is a phase or task owned by the trainee, with the trainer's time a task owned by the trainer, and reduced hours for the trainee afterwards.
3. **Availability marks:** public holiday, personal leave and work from home are separate marks. Holiday and leave count as away; work from home is information only.
4. **Strip:** one row per person above the week dates, showing HOL, LEAVE or WFH on solid dark fills with white bold italic text, clearly different from the pale task bars.
5. **Clash:** a thin red outline on a task's cells where its owner is on holiday or leave during the task. Work from home is not a clash.
6. **Away days inside a task:** the chain counts working days only, so leave and holidays do not move dates by themselves. To plan around them, either extend (add one day to the task that holds each lost day, and to its phase when it has no spare day) or work around (move the task to someone who is available). Say which was used for each, and list the changed hours; a task moved to the lead shows fewer hours because the lead has fewer hours a day.
7. **Legend** for the three marks sits beside the title (Excel) or in the controls card (HTML).

## 5. Overview inputs

1. **Boxes:** Start, End, working days and weeks, plus boxes for any other key fact (for example the source systems), so the key facts are easy to see.
2. **Inputs:** start date, hours per day, allocation, the optional-phase switches and days.
3. **Assumptions:** global assumptions as plain sentences, and per-row assumptions and comments on the plan. A pre-start step (set-up before day 1) is a note on the Overview, not a phase, because it ends before the start date.

## 6. Versions

A plan has a version and a change history (the Changes sheet in Excel, a Changes tab in HTML). Each change records version, date, area, what, why and the effect on end date and hours.

## 7. Moving the plan to a work tracker

The plan maps to work items one-to-one (phase to story, task to task) with dates, estimates, story points, owners, tags and predecessor links. Keep the plan fields complete so the move needs no extra input.
