# Theme

Colours and tokens for the plan. The generator holds them in a theme dict (a new theme is a new entry and a suffixed file name).

## 1. Tokens

| Token       | Value                                      | Use                                                       |
| ----------- | ------------------------------------------ | --------------------------------------------------------- |
| Font        | Calibri 10                                 | Everything. Titles 16 bold, section labels 12 bold.       |
| Header fill | #DCE6F4                                    | Table headers, with dark text #1B2230 and border #BCCBE0. |
| Label fill  | #C3D3EA                                    | Key-fact labels and section bands.                        |
| Value fill  | #D9EEE8                                    | Key-fact value boxes.                                     |
| Band fill   | #E7EAF0                                    | Holidays week and day headers.                            |
| Input       | #FFF8DC fill, #0000FF text, #C9C9C9 border | Every editable cell.                                      |
| Body border | #DDE1E8                                    | Table cells.                                              |
| Muted text  | #5D6779                                    | Help lines.                                               |

## 2. Phase colours

| Type      | Colour  | Used for                              |
| --------- | ------- | ------------------------------------- |
| Discovery | #5B8BD0 | Discovery, analysis and set-up phases |
| Build     | #3FA98C | Build and development phases          |
| Test      | #E0AE4A | Test, QA and acceptance phases        |
| Release   | #9A78CF | Production release and its checks     |
| Buffer    | #CBD0D9 | Contingency                           |

1. **Phase-name cells:** the colour faded 65% toward white (`phase_fade`).
2. **Task bars:** tint 0.6 (`tile`) with the initials in the colour darkened 50%. Phase bars stay a solid, stronger tint.
3. **Tab colours:** Overview slate #7C93B8, plan sheets use the Build and Release colours, Holidays uses Test.

## 3. HTML plan

Same phase colours and fade values as the workbook. Page tokens: background #f6f7f9, card white with border #dde1e8 and radius 10px, ink #1b2230, muted #5d6779, header fill #dce6f4 with border #bccbe0, input #fff8dc with blue text, availability fills #b26a00, #c0392b and #2f6db5, Poppins 14px. See `html.md`.

## 4. Other themes and what was learned

1. **Default stays the light theme** in section 1 and 2. A plan uses another theme only when the entity sets `theme`; a finished plan is not recoloured.
2. **Modern (pastel, distinct):** header #4A5568 with white text, label #E4ECF7, value #F4F6F8, band #E9ECF0, ink #2D3748, Segoe UI; phases sky #7FA7D9, mint #8CCB9B, peach #F2B880, lilac #C49BD2, buffer #D9DDE2; task tint 0.5, phase-name fade 0.6. Kept in the generator as an option, not the default.
3. **Not vivid:** solid saturated fills (a bright red for leave, a strong amber for a holiday, white text on them) read as hard. The availability marks are a pale tint of the mark colour (fade 0.7 toward white) with bold dark text of the same hue (darkened 45%). The clash outline is a muted red.
4. **Distinct hues, soft strength:** a palette of neighbouring muted hues (sage next to moss, sand next to apricot) looks like one colour. Give each phase type its own hue family (blue, green, orange or amber, purple or rose) and soften the strength instead.
5. **One colour per meaning:** the holiday has one colour in the legend, the marks and the plan column; do not use a stronger version in one place.
6. **Offering palette options:** show colours, not hex codes. Render a preview page (a private artifact) with, per option, the swatches and a mock of the same slice of the plan (key boxes, header rows, availability strip, a phase bar and task bars with initials, the legend), draw it with the workbook's own fade and darken rules, and include the current palette for comparison. Recommend one.
7. **Palettes tried for Calculo (2026-12-09), none kept:** Classic muted, Nord, Earth, Jewel (muted), Pastel (distinct), and two softer earthy sets. The user went back to the light theme.
