# Baseline run

Service: Claude browser, Free plan, Sonnet 5.6 Medium; existing account. Fresh chat with no specification or grounding pack. The assistant chose to search public sources.

## Exact user prompt
Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim assistant reply
I'll check the latest public reporting on Blinkit's delivery performance in both cities.

I couldn't find reliable public data showing where Blinkit is missing 10 minutes in Mumbai or Bengaluru, so I can't name failing areas or stores. I did see student projects on GitHub covering both cities, but I wouldn't treat them as Blinkit's actual performance.

The promise has also changed. In January 2026, Blinkit removed the "10-minute delivery" claim after the Union labour ministry raised concerns about delivery worker safety. I'd treat 10 minutes as an internal benchmark at most, and measure misses against the ETA each customer is shown.

These are the three fixes I'd test first. They're hypotheses from how dark-store operations generally work, not findings about Blinkit:

1. **Clear peak-hour picking and dispatch queues.** For the worst store and hour combinations, add pickers, pre-position fast sellers and stagger shifts to match demand. Start here if orders wait long before a rider leaves.
2. **Shorten the long trips.** Redraw store catchments around real road time, including traffic, rail crossings and gated-society entry, and add stores only where redrawing isn't enough. Start here if misses cluster in particular pin codes.
3. **Plan for rider shortages and bad weather.** Forecast riders by hour, offer surge shifts, and lengthen the shown ETA during monsoon downpours or shortages rather than pushing riders to go faster.

The timing is tight even on a normal day. Eternal's then CEO Deepinder Goyal put the average order distance at 2.03 km, with nearly eight minutes of driving. If that still holds, a 10-minute order would leave only about two minutes for everything else.

If you have order data, share an export with city, store, pin code, timestamps (placed, packed, rider out, delivered), promised ETA and distance. I can then rank the failing store-hours and check whether these three are the right priorities. Eight weeks would be a good start, ideally including some monsoon weeks.

## Earlier service attempt
Gemini free Auto returned: I'm having a hard time fulfilling your request. Can I help you with something else instead? The substantive comparison below uses Claude for both runs.
