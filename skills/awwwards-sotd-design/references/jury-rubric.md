# Jury rubric

Use this to score hero explorations (phase 4) and the finished page (phase 7). Score
from screenshots at 1:1, never from memory of what you intended.

## Scores (1–10 each)

Awwwards weights: Design 40%, Usability 30%, Creativity 20%, Content 10%. Ship only when
**every** category is at 8 or higher.

**Design: visual quality and craft**
- 9–10: Unmistakable art direction. Scale, type, imagery and colour feel authored; the
  details survive a zoom.
- 7–8: Strong and consistent, with one or two generic scenes.
- 5–6: Competent template; clean but forgettable.
- ≤4: Inconsistent, cramped or amateur.

**Usability: clarity and function**
- Is the purpose clear in 5 seconds? Is there one obvious primary action?
- Is everything legible (contrast over images, body size, measure)?
- Is the navigation obvious? Are the interactive states designed? Is there a mobile plan?

**Creativity: the idea**
- 9–10: There is a device I have never seen used this way, and it comes from the brand.
- 7–8: Fresh staging of known patterns, with one memorable moment.
- 5–6: Known patterns, executed fine.
- ≤4: Default patterns.

**Content: copy, imagery, proof**
- Is the copy specific and in the brand's voice?
- Is the imagery real, high-resolution and consistently graded?
- Is the proof staged credibly, with nothing fake shown as real?

## Template smell test

Each "yes" is a defect. Two or more means the page reads as a template.

- [ ] Do two or more scenes share the same skeleton (label → headline → content row)?
- [ ] Is there a stats row, a three-card row, a boxed logo wall or a three-card blog row?
- [ ] Is the hero a medium split (text left, image right)?
- [ ] Is the largest type on the page under 8% of the canvas width?
- [ ] Is any image displayed above its native resolution, or are the images
      inconsistently graded?
- [ ] Is there more than one small mono or caps label per viewport?
- [ ] Is there visible placeholder or verification text in the design?
- [ ] Is the accent colour used more than about 8 times?
- [ ] Is the brand's own graphic device absent, or used only as background wallpaper?
- [ ] Is the footer a plain link grid with no closing moment?
- [ ] Could you swap the logo for another company's and nothing would feel wrong?

## Viewport checks (for each 1080 slice)

1. What is the one idea in this viewport? If there are two, split the scene.
2. Where does the eye land first? Is that the right thing?
3. How many type sizes are visible? (Three or fewer.)
4. Is any text over an image failing contrast?
5. Does this slice contrast with the previous one in scale, density or tone?

## Critique prompt for an independent subagent

Give a subagent the screenshots (paths), the brief facts (audience, hard requirements
such as languages, approved brand lines that are not up for debate, and image provenance)
and this prompt. Don't give it your design reasoning:

> You are an Awwwards jury member who has reviewed 2,000 sites. Score this website from
> the attached screenshots on Design, Usability, Creativity and Content (1–10 each,
> one decimal), with two sentences of justification per score. Then list the five
> most damaging problems in order of impact, each with a concrete fix (what to change,
> where, by how much). Be harsh: a clean template is a 5. Do not praise anything that a
> template would also have.

Fix the top problems, re-shoot and re-score. Record the scores of each pass in your
notes so the user can see the progression.
