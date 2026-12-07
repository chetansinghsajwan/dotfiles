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
