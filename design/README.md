# UI and UX design

**Status:** Draft, 2026-12-28. No farmer or officer has tested it. The wireframes show content and order, not final styling.

This document holds the rules for every part of the [one app](../adr/ADR-021-one-app-for-every-user.md). See also the [farmer screens](mobile-app.md) and the [screens for officers, buyers, suppliers and administrators](web-portals.md).

## Who uses it

| Person | Situation | What the design must do |
|---|---|---|
| Farmer | Android phone, often outdoors, weak connection, knows the land well | Short steps, large text, no lost input |
| Family member helping a farmer | Holds the phone and types for the farmer | Say "the field", not "your field", where the user may not be the farmer |
| Field officer (ARPA, scheme officer, instructor) | Moves between office and field; looks after many farmers | Fast entry for assigned areas, usable on a phone |
| Buyer (trader, retailer, consumer) | Plans what to buy, then compares price, place and quantity | Short request form, clear search and honest listing details |
| Supplier | Keeps a catalogue and answers requests | Simple lists with a clear status |
| Regional manager, super admin | Checks and decides from a desk | Tables, filters and a record of actions |

Farmer needs come from one interview (`S-001`) and officer needs from the same source. Treat both as assumptions until the [usability tests](#usability-tests).

## Principles

| ID | Principle | In practice |
|---|---|---|
| UX-1 | Show the bigger picture, let the farmer decide | Show facts and where they come from. Never say "good", "bad", "best" or "avoid" |
| UX-2 | Be honest about the data | Every figure shows its source and date; missing data is stated |
| UX-3 | Ask for one thing at a time | One decision on each phone screen; optional steps can be skipped |
| UX-4 | Never lose what was typed | A failed request keeps the input and offers "Try again" |
| UX-5 | Use the farmer's words | Kanna, Maha, Yala, tank; no technical terms |
| UX-6 | Design in Sinhala first | Review every screen in Sinhala and Tamil before English |
| UX-7 | Protect people | Never show another farmer's plan, or a figure for fewer than five farmers |

## Language

- The user can change language from any screen's menu, and before signing in. Each language is named in its own script: සිංහල, தமிழ், English.
- Sinhala and Tamil text can be longer and taller than English. Buttons grow or wrap. Text is never cut off or shrunk to fit.
- Use line height 1.5 or more, so vowel signs are not clipped.
- Do not build sentences from fragments, because word order differs. Use whole messages with placeholders and plural forms.
- Numbers use Western digits. Dates use day, month name, year. Prices show "Rs." and the unit, such as "Rs. 180 per kg".
- User-entered text, such as a field name, is never translated.

### Key terms

Draft wording by a non-native writer. A native speaker must review it before use.

| English | Sinhala | Tamil |
|---|---|---|
| Paddy land | කුඹුර | வயல் |
| Highland | ගොඩ ඉඩම | மேட்டு நிலம் |
| Maha season | මහ කන්නය | பெரும்போகம் |
| Yala season | යල කන්නය | சிறுபோகம் |
| Planting plan | වගා සැලසුම | பயிர்ச்செய்கைத் திட்டம் |
| Suits well | හොඳින් ගැළපේ | நன்கு பொருந்தும் |
| Suits partly | තරමක් ගැළපේ | ஓரளவு பொருந்தும் |
| Suits poorly | අඩුවෙන් ගැළපේ | குறைவாகப் பொருந்தும் |
| Too few to show | පෙන්වීමට තරම් ගොවීන් නැත | காட்டப் போதுமான விவசாயிகள் இல்லை |
| Try again | නැවත උත්සාහ කරන්න | மீண்டும் முயற்சிக்கவும் |
| Buyers still look for it | ගැනුම්කරුවන් තවමත් සොයයි | வாங்குவோர் இன்னும் தேடுகின்றனர் |
| More planted than usual | වෙනදාට වඩා වැඩියෙන් වගා කර ඇත | வழக்கத்தை விட அதிகம் பயிரிடப்பட்டுள்ளது |
| Depends on the month | මාසය අනුව වෙනස් වේ | மாதத்தைப் பொறுத்தது |
| Market not known | වෙළෙඳපොළ ගැන තොරතුරු නැත | சந்தை பற்றிய தகவல் இல்லை |

The API values `HIGH`, `MEDIUM` and `LOW` appear as "Suits well", "Suits partly" and "Suits poorly".

## Visual style

Plain, calm and readable in sunlight. One light theme. A dark theme can wait.

### Colours

| Token | Value | Use | Contrast |
|---|---|---|---|
| `text` | `#1A1F1B` | Main text | 16.7:1 on white |
| `text-muted` | `#4A534C` | Dates, sources, hints | 7.9:1 on white |
| `primary` | `#1B5E20` | Main button, links, selected item | 7.8:1 with white |
| `surface` | `#FFFFFF` | Cards and forms | |
| `background` | `#F4F6F2` | Page | 15.3:1 with `text` |
| `border` | `#737D75` | Field borders | 4.2:1 on white |
| `error` | `#A31515` | Error text and icon | 7.8:1 on white |
| `notice` | `#FFF1C2` | Test data and missing data banners | 14.8:1 with `text` |
| `plans` | `#1F5F8B` | Farmer plan figures | 6.8:1 on white |
| `estimate` | `#8A4B08` | Officer estimates | 6.7:1 on white |

- Colour is never the only signal. Pair it with a word or an icon.
- Suitability and market signs do not use red, amber and green. That would read as an instruction. A market sign has a plus or minus icon and its text.
- Farmer plans and officer estimates always have different colours, labels and patterns, and are never added together.

### Type, spacing and icons

- Noto Sans, Noto Sans Sinhala and Noto Sans Tamil, included in the app so all users see the same text.
- Phone: body 16 sp, titles 22 sp, key figures 28 sp. Wide screens: body 16 px, tables at least 14 px. Follow the user's own text size setting.
- Spacing in steps of 4. Phone screen margin 16 dp. Touch targets at least 48 dp, with 8 dp between them.
- Icons always have a text label. Crops use one consistent drawing each, with the crop's name.

## Shared components

| Component | Rule |
|---|---|
| Main button | One on each screen, full width on phones, named after the action: "Share plan", not "Submit" |
| Choice cards | Used for up to six options, with an icon and label; longer lists use search |
| Area picker | District, then agrarian area, then tank or scheme; can be searched; "None" is allowed for the tank |
| Season switch | Season and year together: "Maha 2026/27", "Yala 2027" |
| Figure with source | Number, unit, what it counts, and "Farmer plans, updated 28 December 2026" |
| Totals bar list | Horizontal bars with the number written beside each; scale starts at zero |
| Hidden figure | The words "Too few to show" in place of the bar; never zero, blank or a dash |
| Test data banner | "Test data: do not use for farming decisions". Stays visible and cannot be closed |
| Confirmation | Only for actions that lose data; says what is lost and names the action on the button |

## Screen states

Design every screen that loads data in all of these states:

| State | Show |
|---|---|
| Loading | Outline of the content; after 5 seconds, "This is taking longer than usual" |
| Empty | What belongs here and one button to add it |
| Partial | The available content and a clear note on what is missing |
| No connection | "No connection. What you entered is kept", with "Try again" |
| Error | What happened and what to do next, in plain words; a short reference code for support |
| Not found | The same message whether the item is missing or belongs to someone else |
| Too many requests | When to try again |
| Signed out | Sign in, then return to the same place |

Error messages go beside the input they concern and stay until fixed. Never show status codes or server text.

## Accessibility

Target [WCAG 2.2](https://www.w3.org/TR/WCAG22/) level AA in the browser, and the same criteria where they apply on the phone.

- Text contrast at least 4.5:1, and 7:1 for main text on phones, because of sunlight.
- Works with text at 200%, with TalkBack, and in a browser with a keyboard alone.
- Every map task has another way: the area is written as text, and a drawn boundary has a list of corners that can be selected and removed.
- Movement is short and stops when the user has turned animations off.
- No action depends on a time limit, except the SMS code, which can be sent again.

## Privacy in the interface

- Before the first plan is shared, say in one sentence who sees what: "Other farmers see only area totals, never this plan."
- Ask for the phone's position only when "Use my position" is pressed, with the reason. The app works without it.
- Phone numbers are partly hidden in lists. National identity numbers are shown only on the verification screen.
- Consent, export and deletion screens are needed before the pilot, not for Slice 1.

## Usability tests

Test before building the app screens, using clickable wireframes and invented data. Do not record names, phone numbers or real field positions.

Five farmers or family members, and later three officers. Include at least one Tamil speaker and one person who rarely uses apps.

| # | Task | Passes when |
|---|---|---|
| 1 | Add a field and draw its boundary | 4 of 5 finish without help |
| 2 | Find which crop most farmers under the tank plan to grow | 4 of 5 answer correctly |
| 3 | Explain "Too few to show" in their own words | 4 of 5 do not read it as zero |
| 4 | Explain "Suits partly" and what is missing | 4 of 5 are correct |
| 5 | Share a plan, then change it | 4 of 5 finish without help |
| 6 | Say who can see the plan | 5 of 5 are correct |
| 7 | Slice 3: say why one crop stands above another that suits equally well | 4 of 5 are correct |
| 8 | Slice 3: say whether the buyer has promised to buy the harvest | 5 of 5 say no |
| 9 | Slice 3: find the month in which buyers still look for tomato | 4 of 5 are correct |

Fix and repeat any task that fails. Five people show the main problems; they do not prove the design works for everyone.
