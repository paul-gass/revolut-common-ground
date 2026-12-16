# Revolut Common Ground

A standalone, interactive HTML MVP for the supplied service concept: outings everyone accepts, at a price everyone feels comfortable paying.

## Open

Double-click **index.html** or open it in a modern browser. Everything is embedded in the file, including the photographs. No installation, server, internet connection, or account is required.

## Two-minute walkthrough

1. Choose **Choose what works**. Select acceptable plans and optionally star a favourite. Save your private choices.
2. Use **Viewing as Lucía** in the interactive concept controls to switch participants and submit each person's choices. This deliberately simulates separate users in one browser.
3. Choose **Jump to deadline** to reveal the result. The same neutral close appears for missing responses and for no shared option.
4. For a quick demonstration, choose **Try the worked example**. Pizza wins with a €14 maximum per person.
5. As Lucía, choose **Split the shared bill**. A €52 total produces four €13 shares and €39 in guest requests. A €60 total is blocked. Review and create the simulated requests.
6. Close the outing and optionally leave private feedback. **Reset** returns to a fresh round.

**Create a plan** supports 4–6 participants, 2–3 priced options, a meeting point, an outing date, and a deadline. The host casts their own choices before sharing the plan summary.

## Implemented rules

- Only unanimously accepted options qualify. Favourites decide between them; ties use the lower required price, then original option order.
- Choices remain editable until the deadline. No individual vote, response count, or interim ranking appears in the group view.
- Choices are removed from active local state after the result is calculated.
- Linked shares are calculated in integer cents. Every share is checked against the agreed cap; remainder cents follow the original participant order.
- A plan permits one final shared bill. Duplicate creation is blocked, and the host's own share is excluded from requests.
- Free outings and paying separately are supported. Changed groups or offers close the original allocation route.
- Browser storage preserves the current plan after a reload, when available. Reset removes the saved demo state.

## Prototype scope

This is an independent course proposal, not an official or live Revolut product. It is a single-browser frontend prototype. Participant switching, invitations, requests, and external settlements are simulated. No money moves, no email is sent, and no research data is transmitted.

Local storage is accessible to anyone using this browser or inspecting its developer tools. The prototype demonstrates the private interaction design; it does not provide production confidentiality or cross-device voting. Use fictitious names and choices.

A live service would need authenticated guest invitations, access-controlled server storage, server-side vote and cap validation, payment integration, deletion controls, and operational handling of refunds and disputes. The MVP intentionally makes no claim to implement those services.

## Validation

49 automated browser and calculation checks passed in Chrome, including the worked example, unanimity and tie-breaking, explicit “none” responses, hidden individual choices, vote deletion, exact-cent allocation, above-cap rejection, duplicate-bill prevention, local persistence, plan creation, free outings, feedback, and responsive layouts at 320px, 390px, 768px, and 1440px. Desktop and mobile screens were also visually reviewed.

## Assets

Illustrative photographs are embedded from Unsplash. They represent the activities and do not claim to depict a specific venue or Madrid location. Original image identifiers: `photo-1528605248644-14dd04022da1`, `photo-1513104890138-7c749659a591`, `photo-1517248135467-4c7edcad34c4`, and `photo-1441974231531-c6227db76b6e`.

All styling, icons, and interaction code are contained in `index.html`; no external libraries or tracking are used.
