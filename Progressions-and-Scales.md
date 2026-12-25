# NoteDrone: Chord Progressions and Scale Hints

A single music theory reference for the Progression tab. It lists every chord progression NoteDrone ships with, the scale the **Hint** suggests for it, and the **percentage of chord tones** that scale covers. It also explains the theory behind every number: intervals, chords, Roman numerals, scales and the rules the app uses to pick a hint.

> **Generated from the code.** Every chord name, count and percentage below is computed from `ChordProgression`, `ScaleHint` and `ChordReference`. A unit test (`ProgressionDocTests`) fails when this file and the code disagree, so when you change a preset, the hint table or a scale, update the affected rows here too.

## Contents

1. [How to read this document](#1-how-to-read-this-document)
2. [Theory primer](#2-theory-primer)
3. [How the Hint is chosen](#3-how-the-hint-is-chosen)
4. [Scale reference](#4-scale-reference)
5. [Starter presets](#5-starter-presets)
6. [Progressions by scale](#6-progressions-by-scale)
7. [Notes](#7-notes)

## 1. How to read this document

- **Key.** Every example is written in the key of **C**. Moving to another key transposes the chords and the scale by the same amount, so the percentages **do not change with the key**.
- **Spelling.** NoteDrone spells accidentals as sharps, so B♭ appears as A♯ and E♭ as D♯. They are the same pitches. A chord name such as `C♯5` means C with a raised 5th (C augmented), not a C♯ chord.
- **Tones in scale.** Each chord is followed by `(covered/total)`: how many of its notes lie inside the hint scale.
- **Match.** `Covered / total` adds those counts over the whole progression, and **Match** is `covered ÷ total × 100`. Chord tones are counted once for every chord, so a chord that repeats counts each time.
- **Outside the scale.** The chord tones that are not in the scale, written `note in chord` (for example `G♯ in Fm7`). `—` means the scale contains every chord tone.
- **Free and Premium.** On the Free tier only the first starter preset is available; every progression in this document is available on Premium.

## 2. Theory primer

### 2.1 Notes and intervals

Western music divides the octave into 12 equal steps called semitones. An **interval** is the distance in semitones from a root note, and a **scale degree** names it relative to a major scale. The table shows the 12 intervals above C.

| Semitones | Scale degree | Interval | Note above C |
| --- | --- | --- | --- |
| 0 | 1 | Unison (root) | C |
| 1 | ♭2 | Minor 2nd | C♯ |
| 2 | 2 | Major 2nd | D |
| 3 | ♭3 | Minor 3rd | D♯ |
| 4 | 3 | Major 3rd | E |
| 5 | 4 | Perfect 4th | F |
| 6 | ♭5 | Tritone (♭5 / ♯4) | F♯ |
| 7 | 5 | Perfect 5th | G |
| 8 | ♯5 | Minor 6th (♯5) | G♯ |
| 9 | 6 | Major 6th | A |
| 10 | ♭7 | Minor 7th (♭7) | A♯ |
| 11 | 7 | Major 7th | B |

### 2.2 Chords

A **chord** stacks notes above a root. The Drone tab offers these nine chord qualities; progression chords are built from the same intervals.

| Picker | Quality | Semitones | Degrees | Notes on C |
| --- | --- | --- | --- | --- |
| Maj | Major | 0 4 7 | 1 3 5 | C E G |
| Min | Minor | 0 3 7 | 1 ♭3 5 | C D♯ G |
| Aug | Augmented | 0 4 8 | 1 3 ♯5 | C E G♯ |
| Dim | Diminished | 0 3 6 | 1 ♭3 ♭5 | C D♯ F♯ |
| Maj7 | Major 7th | 0 4 7 11 | 1 3 5 7 | C E G B |
| Min7 | Minor 7th | 0 3 7 10 | 1 ♭3 5 ♭7 | C D♯ G A♯ |
| 6th | 6th | 0 4 7 9 | 1 3 5 6 | C E G A |
| Dom7 | Dominant 7th | 0 4 7 10 | 1 3 5 ♭7 | C E G A♯ |
| Lyd | Lydian | 0 6 7 | 1 ♯4 5 | C F♯ G |

### 2.3 Roman numerals

A progression is written as Roman numerals so it works in any key. The numeral counts scale degrees from the key note.

- **Case.** Uppercase is a major chord (`V`), lowercase is minor (`ii`).
- **Accidentals.** A leading `b` or `#` moves the chord root a semitone, so `bVII` in C is B♭ (shown as A♯).
- **Diminished.** `dim` and `m7b5` need a lowercase numeral, for example `viidim`.

| Symbol | Semitones above the key note | Chord in C | Notes |
| --- | --- | --- | --- |
| `I` | 0 | C | C E G |
| `ii` | 2 | Dm | D F A |
| `iii` | 4 | Em | E G B |
| `IV` | 5 | F | F A C |
| `V` | 7 | G | G B D |
| `vi` | 9 | Am | A C E |
| `viidim` | 11 | Bdim | B D F |
| `bII` | 1 | C♯ | C♯ F G♯ |
| `bIII` | 3 | D♯ | D♯ G A♯ |
| `bV` | 6 | F♯ | F♯ A♯ C♯ |
| `bVI` | 8 | G♯ | G♯ C D♯ |
| `bVII` | 10 | A♯ | A♯ D F |

### 2.4 Chord suffixes

Suffixes extend the chord. `7`, `M7`, `m7`, `#5`, `7#5`, `M7#5`, `7b9`, `7#5b9`, `dim`, `dim7` and `m7b5` are accepted in custom progressions.

| Suffix | Meaning | Example | Chord in C | Notes |
| --- | --- | --- | --- | --- |
| `7` | Dominant 7th: adds a ♭7 (also written Dom7) | `V7` | G7 | G B D F |
| `M7` | Major 7th: adds a 7 (also written maj7) | `IM7` | Cmaj7 | C E G B |
| `m7` | Minor 7th: a minor chord with a ♭7 | `iim7` | Dm7 | D F A C |
| `#5` | Raised 5th (augmented) | `I#5` | C♯5 | C E G♯ |
| `7#5` | Dominant 7th with a raised 5th | `V7#5` | G7♯5 | G B D♯ F |
| `M7#5` | Major 7th with a raised 5th | `IM7#5` | Cmaj7♯5 | C E G♯ B |
| `7b9` | Dominant 7th with a ♭9 | `V7b9` | G7♭9 | G B D F G♯ |
| `7#5b9` | Dominant 7th with a raised 5th and ♭9 | `V7#5b9` | G7♯5♭9 | G B D♯ F G♯ |
| `dim` | Diminished triad: ♭3 and ♭5 | `viidim` | Bdim | B D F |
| `dim7` | Fully diminished 7th: ♭3, ♭5 and ♭♭7 | `viidim7` | Bdim7 | B D F G♯ |
| `m7b5` | Half-diminished: minor 7th with a ♭5 | `viim7b5` | Bm7♭5 | B D F A |

### 2.5 Scales and modes

A **scale** is a set of notes inside an octave. The seven-note diatonic scales are the **modes** of the major scale: Ionian, Dorian, Phrygian, Lydian, Mixolydian, Aeolian and Locrian are the same notes started from different degrees. Other scales used here are built differently:

- **Harmonic and melodic minor** alter the natural minor scale. Melodic minor's seventh mode is the **altered** scale.
- **Symmetric scales** repeat the same pattern of steps inside the octave: whole tone, diminished (octatonic) and augmented.
- **Messiaen's modes of limited transposition** (modes 1 to 7) are symmetric scales that can be transposed fewer than 12 times before they repeat their own notes. Mode 1 is the whole-tone scale and mode 2 is the half-whole diminished scale.
- **Blues scales** add a "blue note" (♭5 or ♭3) to a pentatonic scale.

## 3. How the Hint is chosen

The Hint beside **Edit** on the Progression tab names one scale rooted on the chosen key, for example `Hint: C Maj`.

1. **Table lookup.** If the progression's formula is listed in `CoreConstants.Scale.popularProgressions`, that table's scale is used.
2. **Fallback.** Otherwise the scale that contains the most chord tones is used, trying Maj, Min, Mix, Dor, Lyd, Phr, Loc, Harm Min, Mel Min, Alt in that order. A later scale replaces an earlier one only if it scores strictly higher, so ties go to the earlier scale. Symmetric, Messiaen and blues scales are never fallbacks, because their many notes would fit almost anything.
3. **Minimum fit.** The chosen scale must cover at least 80% of the chord tones (75% for Mes 5, where no chord reaches 80%). Otherwise the label reads `Hint: Not found`.

The test is `covered × 100 ≥ total × minimum fit`, using whole numbers, so there is no rounding at the threshold.

### 3.1 Worked example

`i,IV,v,i` is not in the table, so the fallback runs. In C the chords and their notes are:

| Chord | Symbol | Notes |
| --- | --- | --- |
| Cm | `i` | C D♯ G |
| F | `IV` | F A C |
| Gm | `v` | G A♯ D |
| Cm | `i` | C D♯ G |

There are 12 chord tones (3 per chord, the first chord counted twice because it repeats). Each fallback scale on C scores:

| Scale | Notes on C | Covered / total | Match |
| --- | --- | --- | --- |
| Major (Maj) | C D E F G A B | 9/12 | 75% |
| Natural minor (Min) | C D D♯ F G G♯ A♯ | 11/12 | 91.7% |
| Mixolydian (Mix) | C D E F G A A♯ | 10/12 | 83.3% |
| Dorian (Dor) | C D D♯ F G A A♯ | 12/12 | 100% |
| Lydian (Lyd) | C D E F♯ G A B | 8/12 | 66.7% |
| Phrygian (Phr) | C C♯ D♯ F G G♯ A♯ | 10/12 | 83.3% |
| Locrian (Loc) | C C♯ D♯ F F♯ G♯ A♯ | 7/12 | 58.3% |
| Harmonic minor (Harm Min) | C D D♯ F G G♯ B | 10/12 | 83.3% |
| Melodic minor (Mel Min) | C D D♯ F G A B | 11/12 | 91.7% |
| Altered (Alt) | C C♯ D♯ E F♯ G♯ A♯ | 6/12 | 50% |

**Dorian** has the highest score, covering every chord tone, which is above the 80% minimum, so the hint is `Hint: C Dor`. The Dorian scale wins because its natural 6th (A) supplies the major IV chord (F A C) that natural minor lacks.

### 3.2 When the hint is not found

The first three custom progressions below have no table entry and no fallback scale reaching the minimum, so the app shows `Hint: Not found`. The last sits just above the threshold and keeps its hint.

| Formula | Chords in C | Best fallback scale | Covered / total | Match | Result |
| --- | --- | --- | --- | --- | --- |
| `I,bII,bIII,bIV` | C C♯ D♯ E | Phr | 9/12 | 75% | Hint: Not found |
| `I,bII,II,bIII` | C C♯ D D♯ | Min | 8/12 | 66.7% | Hint: Not found |
| `I7,bII7,II7` | C7 C♯7 D7 | Maj | 8/12 | 66.7% | Hint: Not found |
| `I,II,III,IV` | C D E F | Maj | 10/12 | 83.3% | Hint: C Maj |

## 4. Scale reference

All 20 scales a Hint can name, in the order the app lists them. **Steps** are the semitone gaps between neighbouring notes (they add up to 12). **Transpositions** is how many different pitch sets the scale gives across the 12 keys; fewer than 12 means the scale is symmetric.

### 4.1 Identity

| Label | Name | Family | Steps | Notes |
| --- | --- | --- | --- | --- |
| Maj | Major | Mode 1 of the major scale (Ionian) | 2-2-1-2-2-2-1 | 7 |
| Min | Natural minor | Mode 6 of the major scale (Aeolian, natural minor) | 2-1-2-2-1-2-2 | 7 |
| Mix | Mixolydian | Mode 5 of the major scale | 2-2-1-2-2-1-2 | 7 |
| Dor | Dorian | Mode 2 of the major scale | 2-1-2-2-2-1-2 | 7 |
| Lyd | Lydian | Mode 4 of the major scale | 2-2-2-1-2-2-1 | 7 |
| Phr | Phrygian | Mode 3 of the major scale | 1-2-2-2-1-2-2 | 7 |
| Loc | Locrian | Mode 7 of the major scale | 1-2-2-1-2-2-2 | 7 |
| Harm Min | Harmonic minor | Natural minor with a raised 7th | 2-1-2-2-1-3-1 | 7 |
| Mel Min | Melodic minor | Jazz (ascending) melodic minor: minor with raised 6th and 7th | 2-1-2-2-2-2-1 | 7 |
| Alt | Altered | Mode 7 of melodic minor (super-Locrian) | 1-2-1-2-2-2-2 | 7 |
| Dim | Diminished (half-whole, Messiaen mode 2) | Half-whole octatonic; Messiaen mode 2 | 1-2-1-2-1-2-1-2 | 8 |
| Aug | Augmented | Hexatonic built from two interlocking augmented triads | 3-1-3-1-3-1 | 6 |
| Whole | Whole tone (Messiaen mode 1) | Whole-tone hexatonic; Messiaen mode 1 | 2-2-2-2-2-2 | 6 |
| Mes 3 | Messiaen mode 3 | Messiaen mode 3 (limited transposition) | 2-1-1-2-1-1-2-1-1 | 9 |
| Mes 4 | Messiaen mode 4 | Messiaen mode 4 (limited transposition) | 1-1-3-1-1-1-3-1 | 8 |
| Mes 5 | Messiaen mode 5 | Messiaen mode 5 (limited transposition) | 1-4-1-1-4-1 | 6 |
| Mes 6 | Messiaen mode 6 | Messiaen mode 6 (limited transposition) | 2-2-1-1-2-2-1-1 | 8 |
| Mes 7 | Messiaen mode 7 | Messiaen mode 7 (limited transposition) | 1-1-1-2-1-1-1-1-2-1 | 10 |
| Min Blues | Minor blues | Blues hexatonic: minor pentatonic plus the ♭5 blue note | 3-2-1-1-3-2 | 6 |
| Maj Blues | Major blues | Blues hexatonic: major pentatonic plus the ♭3 blue note | 2-1-1-3-2-3 | 6 |

### 4.2 Pitch material

| Label | Degrees | Notes on C | Transpositions | Minimum fit | Table progressions |
| --- | --- | --- | --- | --- | --- |
| Maj | 1 2 3 4 5 6 7 | C D E F G A B | 12 | 80% | 10 |
| Min | 1 2 ♭3 4 5 ♭6 ♭7 | C D D♯ F G G♯ A♯ | 12 | 80% | 5 |
| Mix | 1 2 3 4 5 6 ♭7 | C D E F G A A♯ | 12 | 80% | 5 |
| Dor | 1 2 ♭3 4 5 6 ♭7 | C D D♯ F G A A♯ | 12 | 80% | 3 |
| Lyd | 1 2 3 ♯4 5 6 7 | C D E F♯ G A B | 12 | 80% | 4 |
| Phr | 1 ♭2 ♭3 4 5 ♭6 ♭7 | C C♯ D♯ F G G♯ A♯ | 12 | 80% | 3 |
| Loc | 1 ♭2 ♭3 4 ♭5 ♭6 ♭7 | C C♯ D♯ F F♯ G♯ A♯ | 12 | 80% | 2 |
| Harm Min | 1 2 ♭3 4 5 ♭6 7 | C D D♯ F G G♯ B | 12 | 80% | 4 |
| Mel Min | 1 2 ♭3 4 5 6 7 | C D D♯ F G A B | 12 | 80% | 3 |
| Alt | 1 ♭2 ♭3 ♭4 ♭5 ♭6 ♭7 | C C♯ D♯ E F♯ G♯ A♯ | 12 | 80% | 2 |
| Dim | 1 ♭2 ♭3 3 ♯4 5 6 ♭7 | C C♯ D♯ E F♯ G A A♯ | 3 | 80% | 2 |
| Aug | 1 ♯2 3 5 ♯5 7 | C D♯ E G G♯ B | 4 | 80% | 4 |
| Whole | 1 2 3 ♯4 ♯5 ♭7 | C D E F♯ G♯ A♯ | 2 | 80% | 3 |
| Mes 3 | 1 2 ♭3 3 ♯4 5 ♭6 ♭7 7 | C D D♯ E F♯ G G♯ A♯ B | 4 | 80% | 2 |
| Mes 4 | 1 ♭2 2 4 ♯4 5 ♭6 7 | C C♯ D F F♯ G G♯ B | 6 | 80% | 3 |
| Mes 5 | 1 ♭2 4 ♯4 5 7 | C C♯ F F♯ G B | 6 | 75% | 2 |
| Mes 6 | 1 2 3 4 ♯4 ♭6 ♭7 7 | C D E F F♯ G♯ A♯ B | 6 | 80% | 3 |
| Mes 7 | 1 ♭2 2 ♭3 4 ♯4 5 ♭6 6 7 | C C♯ D D♯ F F♯ G G♯ A B | 6 | 80% | 3 |
| Min Blues | 1 ♭3 4 ♭5 5 ♭7 | C D♯ F F♯ G A♯ | 12 | 80% | 4 |
| Maj Blues | 1 2 ♭3 3 5 6 | C D D♯ E G A | 12 | 80% | 3 |

### 4.3 Character and use

- **Major (Maj).** The reference scale: a stable, bright sound whose seven notes are the chords I ii iii IV V vi vii° stacked in thirds. It fits any progression built from diatonic chords, such as I-IV-V and ii-V-I.
- **Natural minor (Min).** The natural minor (Aeolian) scale. Its chords are i ii° ♭III iv v ♭VI ♭VII, so it suits minor-key progressions that borrow ♭VI and ♭VII.
- **Mixolydian (Mix).** A major scale with a ♭7. The ♭7 gives a relaxed dominant colour, so it is the scale of I-♭VII-IV and of a static I7 vamp.
- **Dorian (Dor).** A minor scale with a natural 6th. The raised 6th lifts the sound compared with Aeolian, which is why i-IV and i7-IV7 vamps are Dorian.
- **Lydian (Lyd).** A major scale with a ♯4. The ♯4 removes the tension of the perfect 4th, giving a floating sound over I-II (the II chord is major because of the ♯4).
- **Phrygian (Phr).** A minor scale with a ♭2. The half step above the root gives the dark, Spanish sound of i-♭II.
- **Locrian (Loc).** The only diatonic mode with a diminished 5th above its root, so its tonic chord is diminished. Rarely a home key, but it fits short ♭II-♭vii cells.
- **Harmonic minor (Harm Min).** Natural minor with a raised 7th, giving a leading tone and a major V (V7) in a minor key. The ♭6 to 7 step is an augmented 2nd.
- **Melodic minor (Mel Min).** Minor with a raised 6th and 7th. In jazz it is the home of the minor-major tonic iM7 and the dominant IV7 (Lydian dominant) that appears above it.
- **Altered (Alt).** Also called super-Locrian or the diminished whole-tone scale. It holds every altered tension of a dominant chord: ♭9, ♯9, ♭5, ♯5 (and ♭13). The ♭4 is the major 3rd spelled enharmonically.
- **Diminished (half-whole, Messiaen mode 2) (Dim).** The half-whole diminished scale alternates half and whole steps starting with a half step. It outlines a dominant 7♭9 chord and repeats every minor third.
- **Augmented (Aug).** Alternates a minor 3rd and a half step. It contains two augmented triads a half step apart, so it fits augmented-chord progressions such as I♯5 and IM7♯5.
- **Whole tone (Messiaen mode 1) (Whole).** Six notes a whole step apart. With no half steps and no perfect 5th it has a dreamy, unresolved sound that matches 7♯5 chords.
- **Messiaen mode 3 (Mes 3).** Repeats the step pattern whole, half, half three times, giving nine notes. It fits pairs such as i and III, where the III chord is major.
- **Messiaen mode 4 (Mes 4).** Eight notes made from the pattern half, half, minor 3rd, half played twice. It matches pairs of chords a tritone apart such as ♭II and V.
- **Messiaen mode 5 (Mes 5).** A six-note mode built from two copies of half, major 3rd, half. Its sparse content means no chord reaches the usual 80% fit, so it uses a 75% minimum.
- **Messiaen mode 6 (Mes 6).** Two whole steps followed by two half steps, repeated. It holds chords a tritone apart such as III and ♭VII.
- **Messiaen mode 7 (Mes 7).** Ten notes: every pitch except the major 3rd and the ♭7. It is very dense, so only a few closely related chord pairs fit.
- **Minor blues (Min Blues).** The minor pentatonic with the ♭5 blue note added. It plays over i7-iv7-v7 and minor-blues changes.
- **Major blues (Maj Blues).** The major pentatonic with the ♭3 blue note added. It plays over I-vi style changes and major-blues phrases.

## 5. Starter presets

The 14 progressions NoteDrone starts with. The list holds at most 15, so there is room for your own. **Source** says whether the scale came from the table or the fallback search.

| # | Formula | Chords in C (tones in scale) | Hint | Covered / total | Match | Outside the scale | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `I,IV,V,I` | C (3/3) · F (3/3) · G (3/3) · C (3/3) | C Maj | 12/12 | 100% | — | Fallback |
| 2 | `i,IV,v,i` | Cm (3/3) · F (3/3) · Gm (3/3) · Cm (3/3) | C Dor | 12/12 | 100% | — | Fallback |
| 3 | `i,bII,bvii,i` | Cm (3/3) · C♯ (3/3) · A♯m (3/3) · Cm (3/3) | C Phr | 12/12 | 100% | — | Fallback |
| 4 | `I,II,vii,I` | C (3/3) · D (3/3) · Bm (3/3) · C (3/3) | C Lyd | 12/12 | 100% | — | Fallback |
| 5 | `I,bVII,IV,I` | C (3/3) · A♯ (3/3) · F (3/3) · C (3/3) | C Mix | 12/12 | 100% | — | Table |
| 6 | `i,bVI,bIII,bVII` | Cm (3/3) · G♯ (3/3) · D♯ (3/3) · A♯ (3/3) | C Min | 12/12 | 100% | — | Table |
| 7 | `idim,bII,bvii,idim` | Cdim (3/3) · C♯ (3/3) · A♯m (3/3) · Cdim (3/3) | C Loc | 12/12 | 100% | — | Fallback |
| 8 | `i,iv,V7,i` | Cm (3/3) · Fm (3/3) · G7 (4/4) · Cm (3/3) | C Harm Min | 13/13 | 100% | — | Table |
| 9 | `iM7,ii,IV7,V7` | Cm(maj7) (4/4) · Dm (3/3) · F7 (4/4) · G7 (4/4) | C Mel Min | 15/15 | 100% | — | Table |
| 10 | `I7#5b9,bVI,bV,I7#5b9` | C7♯5♭9 (5/5) · G♯ (3/3) · F♯ (3/3) · C7♯5♭9 (5/5) | C Alt | 16/16 | 100% | — | Table |
| 11 | `I#5,bVI,iii#5,IM7#5` | C♯5 (3/3) · G♯ (3/3) · Em♯5 (3/3) · Cmaj7♯5 (4/4) | C Aug | 13/13 | 100% | — | Table |
| 12 | `I7#5,II7#5,III7#5,bV7#5` | C7♯5 (4/4) · D7♯5 (4/4) · E7♯5 (4/4) · F♯7♯5 (4/4) | C Whole | 16/16 | 100% | — | Table |
| 13 | `i,III,v,bVI` | Cm (3/3) · E (3/3) · Gm (3/3) · G♯ (3/3) | C Mes 3 | 12/12 | 100% | — | Table |
| 14 | `i7,iv7,v7` | Cm7 (4/4) · Fm7 (3/4) · Gm7 (3/4) | C Min Blues | 10/12 | 83.3% | G♯ in Fm7; D in Gm7 | Table |

## 6. Progressions by scale

Every progression in `CoreConstants.Scale.popularProgressions`, grouped by the scale its hint names. The total is 70 progressions across 20 scales.

### Major (Maj)

*Notes on C: C D E F G A B. Degrees: 1 2 3 4 5 6 7. Minimum fit: 80%.*

The reference scale: a stable, bright sound whose seven notes are the chords I ii iii IV V vi vii° stacked in thirds. It fits any progression built from diatonic chords, such as I-IV-V and ii-V-I.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I,IV,V` | C (3/3) · F (3/3) · G (3/3) | 9/9 | 100% | — |
| `I,V,vi,IV` | C (3/3) · G (3/3) · Am (3/3) · F (3/3) | 12/12 | 100% | — |
| `I,vi,IV,V` | C (3/3) · Am (3/3) · F (3/3) · G (3/3) | 12/12 | 100% | — |
| `I,vi,ii,V` | C (3/3) · Am (3/3) · Dm (3/3) · G (3/3) | 12/12 | 100% | — |
| `I,iii,IV,V` | C (3/3) · Em (3/3) · F (3/3) · G (3/3) | 12/12 | 100% | — |
| `I,IV,I,V` | C (3/3) · F (3/3) · C (3/3) · G (3/3) | 12/12 | 100% | — |
| `ii,V,I` | Dm (3/3) · G (3/3) · C (3/3) | 9/9 | 100% | — |
| `iim7,V7,IM7` | Dm7 (4/4) · G7 (4/4) · Cmaj7 (4/4) | 12/12 | 100% | — |
| `ii,V7,IM7` | Dm (3/3) · G7 (4/4) · Cmaj7 (4/4) | 11/11 | 100% | — |
| `IV,iii,vi,V7,I` | F (3/3) · Em (3/3) · Am (3/3) · G7 (4/4) · C (3/3) | 16/16 | 100% | — |

### Mixolydian (Mix)

*Notes on C: C D E F G A A♯. Degrees: 1 2 3 4 5 6 ♭7. Minimum fit: 80%.*

A major scale with a ♭7. The ♭7 gives a relaxed dominant colour, so it is the scale of I-♭VII-IV and of a static I7 vamp.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I,bVII,IV` | C (3/3) · A♯ (3/3) · F (3/3) | 9/9 | 100% | — |
| `I,bVII` | C (3/3) · A♯ (3/3) | 6/6 | 100% | — |
| `bVII,IV,I` | A♯ (3/3) · F (3/3) · C (3/3) | 9/9 | 100% | — |
| `I,bVII,IV,I` | C (3/3) · A♯ (3/3) · F (3/3) · C (3/3) | 12/12 | 100% | — |
| `I7,bVII` | C7 (4/4) · A♯ (3/3) | 7/7 | 100% | — |

### Dorian (Dor)

*Notes on C: C D D♯ F G A A♯. Degrees: 1 2 ♭3 4 5 6 ♭7. Minimum fit: 80%.*

A minor scale with a natural 6th. The raised 6th lifts the sound compared with Aeolian, which is why i-IV and i7-IV7 vamps are Dorian.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i,IV` | Cm (3/3) · F (3/3) | 6/6 | 100% | — |
| `i7,IV7` | Cm7 (4/4) · F7 (4/4) | 8/8 | 100% | — |
| `i,bVII,IV` | Cm (3/3) · A♯ (3/3) · F (3/3) | 9/9 | 100% | — |

### Lydian (Lyd)

*Notes on C: C D E F♯ G A B. Degrees: 1 2 3 ♯4 5 6 7. Minimum fit: 80%.*

A major scale with a ♯4. The ♯4 removes the tension of the perfect 4th, giving a floating sound over I-II (the II chord is major because of the ♯4).

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I,II` | C (3/3) · D (3/3) | 6/6 | 100% | — |
| `IM7,II` | Cmaj7 (4/4) · D (3/3) | 7/7 | 100% | — |
| `I,II,V` | C (3/3) · D (3/3) · G (3/3) | 9/9 | 100% | — |
| `V,iii,I,II` | G (3/3) · Em (3/3) · C (3/3) · D (3/3) | 12/12 | 100% | — |

### Phrygian (Phr)

*Notes on C: C C♯ D♯ F G G♯ A♯. Degrees: 1 ♭2 ♭3 4 5 ♭6 ♭7. Minimum fit: 80%.*

A minor scale with a ♭2. The half step above the root gives the dark, Spanish sound of i-♭II.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i,bII` | Cm (3/3) · C♯ (3/3) | 6/6 | 100% | — |
| `i,bII,i` | Cm (3/3) · C♯ (3/3) · Cm (3/3) | 9/9 | 100% | — |
| `i,bII,bvii` | Cm (3/3) · C♯ (3/3) · A♯m (3/3) | 9/9 | 100% | — |

### Natural minor (Min)

*Notes on C: C D D♯ F G G♯ A♯. Degrees: 1 2 ♭3 4 5 ♭6 ♭7. Minimum fit: 80%.*

The natural minor (Aeolian) scale. Its chords are i ii° ♭III iv v ♭VI ♭VII, so it suits minor-key progressions that borrow ♭VI and ♭VII.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i,bVI,bIII,bVII` | Cm (3/3) · G♯ (3/3) · D♯ (3/3) · A♯ (3/3) | 12/12 | 100% | — |
| `i,bVII,bVI,bVII` | Cm (3/3) · A♯ (3/3) · G♯ (3/3) · A♯ (3/3) | 12/12 | 100% | — |
| `i,iv,bVII,bIII` | Cm (3/3) · Fm (3/3) · A♯ (3/3) · D♯ (3/3) | 12/12 | 100% | — |
| `i,iv,v` | Cm (3/3) · Fm (3/3) · Gm (3/3) | 9/9 | 100% | — |
| `i,bVI,bVII` | Cm (3/3) · G♯ (3/3) · A♯ (3/3) | 9/9 | 100% | — |

### Locrian (Loc)

*Notes on C: C C♯ D♯ F F♯ G♯ A♯. Degrees: 1 ♭2 ♭3 4 ♭5 ♭6 ♭7. Minimum fit: 80%.*

The only diatonic mode with a diminished 5th above its root, so its tonic chord is diminished. Rarely a home key, but it fits short ♭II-♭vii cells.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `bII,bvii` | C♯ (3/3) · A♯m (3/3) | 6/6 | 100% | — |
| `bvii,bII` | A♯m (3/3) · C♯ (3/3) | 6/6 | 100% | — |

### Harmonic minor (Harm Min)

*Notes on C: C D D♯ F G G♯ B. Degrees: 1 2 ♭3 4 5 ♭6 7. Minimum fit: 80%.*

Natural minor with a raised 7th, giving a leading tone and a major V (V7) in a minor key. The ♭6 to 7 step is an augmented 2nd.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i,iv,V7` | Cm (3/3) · Fm (3/3) · G7 (4/4) | 10/10 | 100% | — |
| `i,V7` | Cm (3/3) · G7 (4/4) | 7/7 | 100% | — |
| `iv,V7,i` | Fm (3/3) · G7 (4/4) · Cm (3/3) | 10/10 | 100% | — |
| `i,iv,V7,i` | Cm (3/3) · Fm (3/3) · G7 (4/4) · Cm (3/3) | 13/13 | 100% | — |

### Melodic minor (Mel Min)

*Notes on C: C D D♯ F G A B. Degrees: 1 2 ♭3 4 5 6 7. Minimum fit: 80%.*

Minor with a raised 6th and 7th. In jazz it is the home of the minor-major tonic iM7 and the dominant IV7 (Lydian dominant) that appears above it.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `iM7,IV7` | Cm(maj7) (4/4) · F7 (4/4) | 8/8 | 100% | — |
| `iM7,V7` | Cm(maj7) (4/4) · G7 (4/4) | 8/8 | 100% | — |
| `iM7,ii,IV7,V7` | Cm(maj7) (4/4) · Dm (3/3) · F7 (4/4) · G7 (4/4) | 15/15 | 100% | — |

### Altered (Alt)

*Notes on C: C C♯ D♯ E F♯ G♯ A♯. Degrees: 1 ♭2 ♭3 ♭4 ♭5 ♭6 ♭7. Minimum fit: 80%.*

Also called super-Locrian or the diminished whole-tone scale. It holds every altered tension of a dominant chord: ♭9, ♯9, ♭5, ♯5 (and ♭13). The ♭4 is the major 3rd spelled enharmonically.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I7#5b9` | C7♯5♭9 (5/5) | 5/5 | 100% | — |
| `I7#5b9,bVI,bV,I7#5b9` | C7♯5♭9 (5/5) · G♯ (3/3) · F♯ (3/3) · C7♯5♭9 (5/5) | 16/16 | 100% | — |

### Diminished (half-whole, Messiaen mode 2) (Dim)

*Notes on C: C C♯ D♯ E F♯ G A A♯. Degrees: 1 ♭2 ♭3 3 ♯4 5 6 ♭7. Minimum fit: 80%.*

The half-whole diminished scale alternates half and whole steps starting with a half step. It outlines a dominant 7♭9 chord and repeats every minor third.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I7b9` | C7♭9 (5/5) | 5/5 | 100% | — |
| `I7b9,I7` | C7♭9 (5/5) · C7 (4/4) | 9/9 | 100% | — |

### Augmented (Aug)

*Notes on C: C D♯ E G G♯ B. Degrees: 1 ♯2 3 5 ♯5 7. Minimum fit: 80%.*

Alternates a minor 3rd and a half step. It contains two augmented triads a half step apart, so it fits augmented-chord progressions such as I♯5 and IM7♯5.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I#5` | C♯5 (3/3) | 3/3 | 100% | — |
| `IM7#5` | Cmaj7♯5 (4/4) | 4/4 | 100% | — |
| `I#5,bVI` | C♯5 (3/3) · G♯ (3/3) | 6/6 | 100% | — |
| `I#5,bVI,iii#5,IM7#5` | C♯5 (3/3) · G♯ (3/3) · Em♯5 (3/3) · Cmaj7♯5 (4/4) | 13/13 | 100% | — |

### Whole tone (Messiaen mode 1) (Whole)

*Notes on C: C D E F♯ G♯ A♯. Degrees: 1 2 3 ♯4 ♯5 ♭7. Minimum fit: 80%.*

Six notes a whole step apart. With no half steps and no perfect 5th it has a dreamy, unresolved sound that matches 7♯5 chords.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I7#5` | C7♯5 (4/4) | 4/4 | 100% | — |
| `I7#5,bVII7#5` | C7♯5 (4/4) · A♯7♯5 (4/4) | 8/8 | 100% | — |
| `I7#5,II7#5,III7#5,bV7#5` | C7♯5 (4/4) · D7♯5 (4/4) · E7♯5 (4/4) · F♯7♯5 (4/4) | 16/16 | 100% | — |

### Messiaen mode 3 (Mes 3)

*Notes on C: C D D♯ E F♯ G G♯ A♯ B. Degrees: 1 2 ♭3 3 ♯4 5 ♭6 ♭7 7. Minimum fit: 80%.*

Repeats the step pattern whole, half, half three times, giving nine notes. It fits pairs such as i and III, where the III chord is major.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i,III` | Cm (3/3) · E (3/3) | 6/6 | 100% | — |
| `i,III,v,bVI` | Cm (3/3) · E (3/3) · Gm (3/3) · G♯ (3/3) | 12/12 | 100% | — |

### Messiaen mode 4 (Mes 4)

*Notes on C: C C♯ D F F♯ G G♯ B. Degrees: 1 ♭2 2 4 ♯4 5 ♭6 7. Minimum fit: 80%.*

Eight notes made from the pattern half, half, minor 3rd, half played twice. It matches pairs of chords a tritone apart such as ♭II and V.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `bII,V` | C♯ (3/3) · G (3/3) | 6/6 | 100% | — |
| `iv,vii` | Fm (3/3) · Bm (3/3) | 6/6 | 100% | — |
| `bII,V,iv,vii` | C♯ (3/3) · G (3/3) · Fm (3/3) · Bm (3/3) | 12/12 | 100% | — |

### Messiaen mode 5 (Mes 5)

*Notes on C: C C♯ F F♯ G B. Degrees: 1 ♭2 4 ♯4 5 7. Minimum fit: 75%.*

A six-note mode built from two copies of half, major 3rd, half. Its sparse content means no chord reaches the usual 80% fit, so it uses a 75% minimum.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `IM7,bVM7` | Cmaj7 (3/4) · F♯maj7 (3/4) | 6/8 | 75% | E in Cmaj7; A♯ in F♯maj7 |
| `bII7,V7` | C♯7 (3/4) · G7 (3/4) | 6/8 | 75% | G♯ in C♯7; D in G7 |

### Messiaen mode 6 (Mes 6)

*Notes on C: C D E F F♯ G♯ A♯ B. Degrees: 1 2 3 4 ♯4 ♭6 ♭7 7. Minimum fit: 80%.*

Two whole steps followed by two half steps, repeated. It holds chords a tritone apart such as III and ♭VII.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `III,bVII` | E (3/3) · A♯ (3/3) | 6/6 | 100% | — |
| `III7,bVII7` | E7 (4/4) · A♯7 (4/4) | 8/8 | 100% | — |
| `III,bVII,iv,vii` | E (3/3) · A♯ (3/3) · Fm (3/3) · Bm (3/3) | 12/12 | 100% | — |

### Messiaen mode 7 (Mes 7)

*Notes on C: C C♯ D D♯ F F♯ G G♯ A B. Degrees: 1 ♭2 2 ♭3 4 ♯4 5 ♭6 6 7. Minimum fit: 80%.*

Ten notes: every pitch except the major 3rd and the ♭7. It is very dense, so only a few closely related chord pairs fit.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `IV,bVI` | F (3/3) · G♯ (3/3) | 6/6 | 100% | — |
| `ii,bVI` | Dm (3/3) · G♯ (3/3) | 6/6 | 100% | — |
| `IV,bVI,bII` | F (3/3) · G♯ (3/3) · C♯ (3/3) | 9/9 | 100% | — |

### Minor blues (Min Blues)

*Notes on C: C D♯ F F♯ G A♯. Degrees: 1 ♭3 4 ♭5 5 ♭7. Minimum fit: 80%.*

The minor pentatonic with the ♭5 blue note added. It plays over i7-iv7-v7 and minor-blues changes.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `i7,iv7,v7` | Cm7 (4/4) · Fm7 (3/4) · Gm7 (3/4) | 10/12 | 83.3% | G♯ in Fm7; D in Gm7 |
| `i7,iv7` | Cm7 (4/4) · Fm7 (3/4) | 7/8 | 87.5% | G♯ in Fm7 |
| `i7,iv7,i7,v7` | Cm7 (4/4) · Fm7 (3/4) · Cm7 (4/4) · Gm7 (3/4) | 14/16 | 87.5% | G♯ in Fm7; D in Gm7 |
| `i7,bIII` | Cm7 (4/4) · D♯ (3/3) | 7/7 | 100% | — |

### Major blues (Maj Blues)

*Notes on C: C D D♯ E G A. Degrees: 1 2 ♭3 3 5 6. Minimum fit: 80%.*

The major pentatonic with the ♭3 blue note added. It plays over I-vi style changes and major-blues phrases.

| Formula | Chords in C (tones in scale) | Covered / total | Match | Outside the scale |
| --- | --- | --- | --- | --- |
| `I,vi` | C (3/3) · Am (3/3) | 6/6 | 100% | — |
| `I,vi7` | C (3/3) · Am7 (4/4) | 7/7 | 100% | — |
| `I,vi,IV` | C (3/3) · Am (3/3) · F (2/3) | 8/9 | 88.9% | F in F |

## 7. Notes

- **Custom progressions** use the same rules: a formula that exactly matches a table entry gets the table's scale, anything else goes through the fallback search. Table matching is on the exact formula text, so `I,IV,V` and `I,IV,V,I` are different entries.
- **Where the data lives.** Presets are `CoreConstants.Progression.presetFormulas`, the table is `CoreConstants.Scale.popularProgressions`, scale intervals are in `CoreConstants.Scale`, and the selection logic is `ScaleHint`.
- **Chord tones above the octave.** A ♭9 is counted as its pitch class (♭2), so it is covered by any scale that contains the ♭2.
- **Keeping this document current.** After changing a preset, the table or a scale, update the matching rows; `ProgressionDocTests` reports which rows differ.
