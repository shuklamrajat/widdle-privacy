# Content for the Widdle Studio Apps site. Every fact here comes from the
# App Store text each app was sent to Apple with (store/<app>/app-store.md on
# its listing branch) and from the app code (backup counts, button names).

EMAIL = "studioswiddle@gmail.com"
SIGN = "Devs at Widdle Studios"
PRICE = "$9.99 a year"
STATUS = "In App Store review. Coming soon for iPhone and iPad."

# Shared answers, worded per app with {name}.
def common_faq(a):
    n = a["name"]
    out = []
    out.append(("Do I need an account?",
        f"No. {n} has no account, no sign-up and no login. Open it and start."))
    out.append(("Where is my data kept?",
        f"On your iPhone or iPad, inside {n}'s own storage. We don't run a server for it, nothing you type is uploaded by us, and we never see it."))
    out.append(("Does it back up my data?",
        f"Yes. {n} makes a backup on your device once a day and keeps the last {a['keep']}. "
        "Before any restore it keeps a safety copy first, and it shows you what a backup holds before you restore it. "
        "You can also save a backup file to iCloud Drive, Files or email whenever you like."))
    out.append(("How do I move to a new phone?",
        f"On your old phone, open Settings, then {a['backup_screen']}, and tap Save a backup file. Keep the file in iCloud Drive, Files or email. "
        f"On the new phone, install {n}, open the same screen and tap Restore from a file."))
    out.append((f"What does {n} Pro cost?",
        f"{PRICE} after a 7-day free trial, in US dollars. The App Store shows the price in your own currency before you buy. "
        "Pro renews each year unless you cancel at least 24 hours before the period ends."))
    out.append(("How do I cancel Pro?",
        "Open the Settings app on your iPhone, tap your name, then Subscriptions, and pick "
        f"{n}. Deleting the app does not cancel the subscription. Cancel at least 24 hours before the free trial ends and you won't be charged."))
    out.append(("I bought Pro before. How do I get it back?",
        f"In {n}, open Settings, tap Upgrade to Pro, then tap Restore purchase. Use the same Apple Account you bought it with."))
    out.append(("Why is there an ad?",
        f"The free version shows one small banner ad from Google AdMob, which keeps {n} free. "
        f"Nothing you type is ever used for ads, and {n} never asks to track you. Pro removes the ad."))
    out.append(("Does it work offline?",
        f"Yes. Everything you log works with no signal. Only the ad needs the internet."))
    out.append(("Is there an Android version?",
        "Not right now. We are starting with iPhone and iPad."))
    out.append(("Something isn't working. What should I do?",
        f"Email us at {EMAIL}. Tell us which iPhone or iPad you use and what you were trying to do, and a screenshot helps a lot. "
        "We read every message and usually reply within two working days."))
    return out

APPS = [
  dict(
    slug="wagebird", name="Wagebird", store_name="Wagebird: Hours & Pay Tracker",
    color="#0a828e", color2="#f5b400", soft="#e3f4f3", ink="#064e58",
    tagline="Know your pay before payday.",
    subtitle="Shifts, overtime & paycheck",
    blurb="A friendly hours tracker and overtime calculator. Tap to clock in, tap to clock out, and Wagebird works out regular hours, overtime and double time with the rules your job actually uses.",
    keep=7, backup_screen="Backup and restore",
    shots=["01", "02", "03"],
    shot_alt=["Wagebird week view with pay", "Wagebird pay totals with overtime", "Meet Wagebird, the little bird"],
    steps=[("Add your job", "Its name, hourly rate and overtime rules."),
           ("Clock in and out", "One tap when you start, one when you finish."),
           ("See your pay", "This week, or any dates you pick, split into regular, overtime and double time.")],
    features=[
      ("⏱️", "Log shifts your way", ["Clock in and out with one tap, or add a shift afterwards", "Overnight shifts that cross midnight count as one shift", "Unpaid breaks come off automatically", "Overlapping shifts are caught before they're saved"]),
      ("💰", "Overtime, worked out right", ["Daily overtime, weekly overtime and daily double time", "Your own multipliers: time and a half, double time or your contract's", "Pick when your work week and workday start", "Daylight saving nights are handled"]),
      ("🧾", "Shows its working", ["Every total splits into regular, overtime and double-time pay", "A pay split bar shows how much came from overtime", "Change your rate and past shifts keep the rate they were worked at"]),
      ("📊", "Your week at a glance", ["This week's hours and pay, front and centre", "A day-by-day chart of regular time and overtime", "Pay totals for any dates you choose"]),
      ("📄", "Timesheets for payroll", ["PDF timesheet for your manager or payroll (Pro)", "CSV for Excel, Google Sheets or Numbers (Pro)", "More than one job, each with its own rules (Pro)"]),
      ("🔒", "Private by default", ["No account and no sign-up", "Shifts stay on your phone, never uploaded by us", "Daily backups on your phone, and backup files you keep"]),
    ],
    free="One job with unlimited shifts, every overtime rule and pay totals.",
    pro=["Timesheet export as PDF and CSV", "More than one job", "No ads"],
    extra_faq=[
      ("How do I log a shift?", "Tap Clock in when you start and Clock out when you finish. Forgot? Tap Add shift and enter it afterwards. You can fix a forgotten clock-out later too."),
      ("My overtime looks wrong. What should I check?", "Open Jobs, pick your job and check its overtime rules: daily overtime, weekly overtime and double time each have their own limit and multiplier. Also check the day your work week starts and the time your workday starts, so night shifts land on the right day."),
      ("Does a night shift count as one shift?", "Yes. A shift that crosses midnight counts as one shift, and daylight saving nights are counted correctly, so a 9-hour night shift is 9 hours."),
      ("Can I give one shift a different rate?", "Yes. Set a different hourly rate on that shift when the job pays extra, and the rest keep the job's rate."),
      ("Can I export a timesheet?", "Yes, with Pro. Make a PDF timesheet or a CSV file for any dates, then send it wherever you choose."),
    ],
    note="Wagebird is a calculator to help you check your pay. Overtime law differs by country, state and contract, so confirm the rules that apply to you with your employer or payslip.",
  ),
  dict(
    slug="tipwell", name="Tipwell", store_name="Tipwell: Tip & Shift Tracker",
    color="#177347", color2="#f2c230", soft="#e6f3ea", ink="#0c4a2d",
    tagline="Know what you really made tonight.",
    subtitle="Tips, tip-out & hourly pay",
    blurb="A tip tracker for servers, bartenders and delivery drivers. Cash tips, card tips and tip-out go in; your real take-home and your real hourly rate come out, shift by shift.",
    keep=14, backup_screen="Backup & restore",
    shots=["01", "02", "03"],
    shot_alt=["Tipwell week totals", "Tipwell shift form", "Tipwell tip-out setup"],
    steps=[("Add your job", "Its hourly wage and tip-out rule."),
           ("Log each shift", "Your hours and tips at the end of the night."),
           ("See the truth", "Take-home and hourly rate for the night, week, month and year.")],
    features=[
      ("⏱️", "Log a shift in seconds", ["Only the hours are required, so cash-only and no-tip nights are fine", "Start and end times, or just the total hours", "Shifts past midnight count as one shift", "Notes for each shift"]),
      ("💸", "Tip-out, worked out", ["Set a rule once: a percent of sales, of tips, or a flat amount", "Change it for one night without changing your rule", "Add tip-in from coworkers", "Cash in pocket shown before you save"]),
      ("📊", "Your numbers, clearly", ["Take-home for the week, month, year or all time", "Your real hourly rate, wages included", "Which night of the week pays best", "A tax set-aside, so you know what to put away"]),
      ("👔", "Every job, one app", ["Server, bartender, delivery or anything else", "Each job keeps its own wage, tip-out rule and pay period", "Archive an old job without losing its shifts", "More than one job with Pro"]),
      ("🛡️", "Never lose a night", ["A backup on your phone every day, the last 14 kept", "Every restore keeps a safety copy first", "New phone? Restore your backup on the first screen"]),
      ("📄", "Export for taxes", ["PDF report for any week, month or year (Pro)", "CSV for Excel, Google Sheets or your accountant (Pro)"]),
    ],
    free="One job with unlimited shifts, tip-outs and pay periods.",
    pro=["PDF and CSV exports", "More than one job", "No ads"],
    extra_faq=[
      ("How do I log a shift?", "Tap the + button, enter your hours, your cash and card tips and any tip-out, and save. Your take-home is worked out for you."),
      ("How is tip-out worked out?", "Each job has its own tip-out rule: a percent of sales, a percent of tips or a flat amount. Change it under Jobs. You can also change it for one night without changing the rule."),
      ("Is the tax set-aside tax advice?", "No. It's a rough guide to how much to put away. Check what you owe with a tax professional."),
      ("Can I track more than one job?", "Yes, with Pro. Each job keeps its own wage, tip-out rule and pay period, and you can compare your hourly rate across jobs."),
      ("Can I restore when I first open the app?", "Yes. Moving to a new phone? Tipwell offers to restore your backup on the first screen."),
    ],
    note="The tax set-aside is a rough guide, not tax advice.",
  ),
  dict(
    slug="wrenchnote", name="Wrenchnote", store_name="Wrenchnote: Car & Fuel Log",
    color="#3646b6", color2="#ff7a45", soft="#e9ebfa", ink="#1b2470",
    tagline="See what your car really costs.",
    subtitle="MPG, service reminders & costs",
    blurb="A fuel log, MPG tracker and car maintenance reminder in one friendly app. Log a fill-up in seconds and Wrenchnote works out your real fuel economy, tank by tank.",
    keep=7, backup_screen="Backup and restore",
    shots=["01", "02", "03"],
    shot_alt=["Wrenchnote fuel economy", "Wrenchnote service reminders", "Wrenchnote running costs"],
    steps=[("Add your car", "A name and, if you like, make, model and year."),
           ("Log each fill-up", "The odometer, the fuel and what you paid."),
           ("Watch it build", "Economy, costs and service reminders add up on their own.")],
    features=[
      ("⛽", "Fuel economy you can trust", ["Full-to-full method, worked out for you", "Partial fill-ups roll into the next full tank", "Missed a fill-up? That tank is left out", "Odometer checks catch typos"]),
      ("📏", "Your units, your way", ["L/100 km, km/L, US mpg or UK mpg", "Kilometres or miles, litres or gallons", "Switch any time: history is shown in the units you pick"]),
      ("🔧", "Service reminders", ["By time, by distance or both, whichever comes first", "A ring shows how much of the interval is used", "Log a service and its reminder resets", "A full service history with costs"]),
      ("💸", "Every cost in one place", ["Total running cost, split between fuel and service", "Six months of spending on a chart", "Cost per km or mile, from real driving"]),
      ("🚗", "Every vehicle (Pro)", ["Cars, motorbikes, vans and trucks", "Each with its own history", "CSV and PDF history, handy when you sell"]),
      ("🔒", "Private by default", ["No account and no sign-up", "Logs stay on your phone, never uploaded by us", "Daily backups on your phone, and backup files you keep"]),
    ],
    free="One vehicle with unlimited fill-ups, reminders, services and cost reports.",
    pro=["More vehicles", "CSV and PDF history", "No ads"],
    extra_faq=[
      ("Why is my fuel economy missing?", "Economy is measured from one full tank to the next, so it needs two full fill-ups in a row. A partial fill-up is carried into the next full tank, and a tank with a missed fill-up is left out so it can't skew your average."),
      ("How do service reminders work?", "Add a reminder by date, by distance or both, such as oil every 6 months or 5,000 km. Wrenchnote reminds you when the first of those comes due, and logging the service resets it."),
      ("Can I use miles and gallons?", "Yes. Open Settings to choose distance, fuel and economy units, and your currency. Your history is stored once and shown in the units you choose."),
      ("I added an old fill-up. Will the numbers update?", "Yes. Add a fill-up from the past and the history is worked out again."),
      ("Can I track more than one car?", "Yes, with Pro. Track every car, motorbike, van or truck you own, each with its own history."),
    ],
    note="",
  ),
  dict(
    slug="housetally", name="Housetally", store_name="Housetally: Belongings Tracker",
    color="#b25847", color2="#f3b33d", soft="#fbeee6", ink="#6e2f24",
    tagline="Everything you own, tallied.",
    subtitle="Home inventory & warranties",
    blurb="A home inventory for insurance, moving and warranties. Snap a photo, add the price, and every item lands in its room with its receipt and warranty, ready for a claim.",
    keep=7, backup_screen="Backup and restore",
    shots=["01", "03", "04"],
    shot_alt=["Housetally rooms and home value", "Housetally warranties counting down", "Meet Housetally, room by room"],
    steps=[("Pick a room", "Living room, Kitchen, Bedroom, Office and Garage are ready."),
           ("Add an item", "A photo, what you paid, its receipt and warranty."),
           ("Be ready", "Your home's total adds up, and a claim report is one tap away.")],
    features=[
      ("🏠", "Room by room", ["Photos from your camera or gallery", "Brand, serial number, purchase date, price and today's value", "Each room shows its count and worth", "Search by name, brand, category or serial"]),
      ("🧾", "Receipts and warranties", ["Keep the receipt photo with the item", "Warranty end dates worked out from months", "What's ending soon comes first, with a countdown", "Active and expired at a glance"]),
      ("📄", "Claim-ready report (Pro)", ["One PDF, room by room, with photos and receipts", "A summary of items, value, photos and receipts", "A CSV for Excel, Google Sheets or Numbers"]),
      ("💡", "Why keep an inventory?", ["After a fire, flood or burglary, insurers ask what was lost", "Photos and receipts make a claim faster and fairer", "Just as handy for moving or renting"]),
      ("🔒", "Private by default", ["No account and no sign-up", "Photos and details stay on your phone", "Delete an item and its photos go too"]),
      ("🛡️", "Backups included", ["A backup on your phone every day", "Backup files include every photo and receipt", "Restore on a new phone in a few taps"]),
    ],
    free="Up to 25 items, with rooms, photos, receipts and warranties.",
    pro=["Unlimited items", "Insurance PDF and CSV export", "No ads"],
    extra_faq=[
      ("How do I add an item?", "Tap Add item, take or pick a photo, and fill in what you know: name, room, brand, serial number, price and warranty."),
      ("How many items can I add for free?", "Up to 25 items. Pro adds unlimited items and the insurance PDF and CSV."),
      ("Where are my photos kept?", "Inside the app on your device. They are included when you save a backup file, and they are deleted from your phone when you delete the item."),
      ("Do I need to enter today's value?", "No. If you leave it blank, the price you paid is used in your totals."),
      ("Can Housetally value my things or guarantee a claim?", "No. It keeps your records in order. Check what your insurer needs for a claim."),
    ],
    note="Housetally helps you keep records for insurance. It doesn't value items or guarantee a claim.",
  ),
  dict(
    slug="glowshelf", name="Glowshelf", store_name="Glowshelf: Skincare Tracker",
    color="#9e476a", color2="#f7b6c8", soft="#fbe8ee", ink="#5e2340",
    tagline="Your beauty shelf, glowing and never expired.",
    subtitle="Expiry dates, routines & spend",
    blurb="Every skincare, makeup, hair, body and fragrance product you own in one calm, pretty place. Glowshelf tells you what to use today and what is about to turn.",
    keep=14, backup_screen="Backup & restore",
    shots=["01", "02", "03"],
    shot_alt=["Glowshelf today's routine", "Glowshelf shelf with expiry dates", "Glowshelf routine rhythms"],
    steps=[("Add your products", "Snap a photo, or let Lumi the little jar draw one."),
           ("Set the opened date", "Pick its open-jar months, like 6M or 12M."),
           ("Follow Today", "Only the steps due today, and what's expiring soon.")],
    features=[
      ("✨", "Routines that know the day", ["Morning and evening routines, ready on day one", "Every day, every few days, or chosen weekdays", "Retinol every third night? Today only shows what's due", "Tick a step, or Done all"]),
      ("🌸", "Never use an expired product", ["Opened date plus open-jar months", "Uses the printed date if that comes first", "Mascara and liquid liner start at 3 months", "An Expiring soon strip on Today"]),
      ("💄", "Your whole shelf", ["In use, unopened, finished and wishlist", "Search by name, brand or shade", "Last used and how often you reached for it", "Duplicate a backup bottle in one tap"]),
      ("💸", "Spend on purpose (Pro)", ["A monthly budget ring", "No-buy streaks and a wishlist cool-off", "Cost per use and project pan", "A 12-week usage calendar"]),
      ("🛡️", "Never lose your shelf", ["A backup on your phone every day, photos included", "The last 14 kept", "Restore your backup on the first screen"]),
      ("🔒", "Private by design", ["No account and no sign-up", "Stored on your phone, never uploaded by us", "Works offline"]),
    ],
    free="Up to 40 products and two routines, with expiry dates, Today, photos and daily backups.",
    pro=["Your whole collection and unlimited routines", "Spend, no-buy streaks, project pan and cost per use", "The usage calendar and CSV and PDF export", "No ads"],
    extra_faq=[
      ("How is the expiry date worked out?", "From the day you opened the product and the open-jar months you pick (the little open jar symbol on the pack, like 6M or 12M). If the printed expiry date comes first, Glowshelf uses that. Mascara and liquid liner start at 3 months."),
      ("Can a step repeat every few days?", "Yes. Give each routine step its own rhythm: every day, every few days, or chosen weekdays. Today only shows the steps that are due."),
      ("I forgot to tick last night. Can I fix it?", "Yes. Go back a day on Today and tick it."),
      ("How many products are free?", "Up to 40 products and two routines. Pro unlocks your whole collection and unlimited routines."),
      ("Is the expiry date a safety rating?", "No. It's a reminder worked out from the dates you enter. If a product looks, smells or feels off, trust that."),
    ],
    note="Expiry dates are a helpful reminder worked out from the dates you enter, not a safety guarantee.",
  ),
  dict(
    slug="stashbird", name="Stashbird", store_name="Stashbird: Pumping Log",
    color="#d9694f", color2="#8fb59a", soft="#fdeee4", ink="#7a3422",
    tagline="One tap to start pumping.",
    subtitle="Pump timer & breast milk stash",
    blurb="A pumping log and milk stash tracker made for real days and long nights. One tap to start, one tap to stop, two numbers to type, and a freezer stash that always shows the bag to use first.",
    keep=14, backup_screen="Backup & restore",
    shots=["01", "02", "03"],
    shot_alt=["Stashbird one-tap pump timer", "Stashbird time since last pump", "Stashbird milk stash, oldest first"],
    steps=[("Tap Start pumping", "A big button, made for one free hand at 3 AM."),
           ("Tap to stop", "Enter left and right, or one total, in mL or oz."),
           ("Stash it", "Bag the milk, and Use next keeps the oldest on top.")],
    features=[
      ("🍼", "One tap to start", ["A timer that keeps running even if the app closes", "Left and right, or one total, in mL or oz", "Zero counts too: every session is logged", "Add a past session in seconds"]),
      ("⏰", "Next pump, from when you stopped", ["Counted from the end of your last session", "A longer gap at night if you want one", "Time since last pump, right on Today"]),
      ("🧊", "Your stash, oldest first", ["Room, fridge, freezer or deep freezer", "Use next puts the bag to use soonest on top", "Thawed bags show their 24-hour window", "How many days of bottles your stash covers"]),
      ("📊", "Your day at a glance", ["Today's total against your goal, as a ring", "The last 7 days as a chart", "Pro adds averages, left vs right and 30-day charts"]),
      ("🌙", "Built for night pumps", ["A gentle dark mode", "Big buttons and few words"]),
      ("📄", "Export for daycare (Pro)", ["PDF or CSV of any date range", "Sessions, each side and daily totals"]),
    ],
    free="The timer, unlimited sessions, the milk stash, history, the 7-day chart and daily backups.",
    pro=["PDF and CSV export of any date range", "Advanced stats and 30-day charts", "No ads"],
    extra_faq=[
      ("Does the timer stop if I close the app?", "No. The timer keeps running even if the app closes. Tap it to stop and enter your amounts."),
      ("When is my next pump due?", "Stashbird counts your next pump from the end of your last session, not the start. You can set a longer gap at night."),
      ("Are the milk storage times medical advice?", "No. They are the CDC's general guidance for healthy, full-term babies, clearly labelled in the app. Follow your doctor's or lactation consultant's advice, especially for a premature or ill baby."),
      ("Can I use ounces?", "Yes. Stashbird logs in mL or oz, and you can log left and right or one total."),
      ("Can I share my log with daycare or my consultant?", "Yes, with Pro. Export a PDF or CSV of any date range with every session, each side and daily totals."),
    ],
    note="Stashbird is a log, not a medical device.",
  ),
]

READER = dict(
  name="Widdle Reader", tagline="A cozy audiobook player",
  blurb="Turns the audiobook files you already own into a private library. No ads, no tracking and no account.",
  site="https://widdlereaderapp.web.app/",
  store="https://apps.apple.com/app/id6851286859",
  icon="https://widdlereaderapp.web.app/icons/Icon-192.png",
  color="#e0a24a",
)

STUDIO_FAQ = [
  ("Who makes these apps?", f"Widdle Studios, a small app studio. Every app is made and looked after by the same small team, and we sign everything as {SIGN}."),
  ("Do any of the apps need an account?", "No. None of our apps has an account, a sign-up or a login."),
  ("Do you collect my data?", "No. What you type stays on your device, inside the app. We don't run servers for the apps and we never see your entries. The free versions show one banner ad from Google AdMob, which collects some device data to show ads; your entries are never part of it. Each app's privacy policy has the details."),
  ("What does Pro cost?", f"Each app has its own Pro, at {PRICE} after a 7-day free trial, bought through the App Store. Pro unlocks that app's extra features and removes the ad."),
  ("When can I download them?", "All six new apps are in App Store review now. They will be on the App Store for iPhone and iPad soon. Widdle Reader is already available."),
  ("Is there an Android version?", "Not right now. We are starting with iPhone and iPad."),
  ("Will I lose my data if I lose my phone?", "Every app makes a backup on your device each day, and you can save a backup file to iCloud Drive, Files or email at any time. Keep one of those files somewhere safe and you can restore everything on a new phone."),
  ("How do I get help?", f"Email {EMAIL}. We read every message and usually reply within two working days."),
]

# Human side of each app: the moment it's there for, what it replaces, and
# the scenes it helps with. Written as scenes in the second person, not quotes.
HUMAN = {
 "glowshelf": dict(time="6:45 AM", night=False,
   scene="Bathroom light, half awake. Today shows only the steps due this morning, and a quiet note that your vitamin C serum turns next week.",
   headline="Use it up before it turns.",
   before=["A drawer of half-used bottles with no dates on them", "Trying to remember which night is retinol night", "Buying a third of something you already own"],
   now=["A good-until date worked out from the day you opened it", "Today shows only the steps that are due", "Budget, no-buy streaks and cost per use, if you want them (Pro)"],
   moments=[("Standing in the store aisle", "Search your shelf by name or shade before you buy another one."),
            ("Retinol every third night", "Give a step its own rhythm and Today keeps count for you."),
            ("Clearing out the cabinet", "Expiring soon sits at the top, oldest first, so you know what to toss.")]),
 "wrenchnote": dict(time="8:10 AM", night=False,
   scene="A quick fill-up on the way to work. Thirty seconds at the pump, and your real mileage is worked out before you pull away.",
   headline="Know your car before it surprises you.",
   before=["Receipts stuffed in the glovebox", "Finding out the oil change is late from a warning light", "Guessing what the car really costs each month"],
   now=["Real fuel economy, worked out tank by tank", "A reminder before service is due, by date or distance", "Every cost in one place, with a history you can show when you sell (Pro)"],
   moments=[("At a pump with no signal", "Log it anyway. Wrenchnote works offline."),
            ("Topping up halfway", "Partial fills roll into the next full tank, so your average stays honest."),
            ("Selling the car", "Hand the buyer a PDF of every fill-up and service (Pro).")]),
 "wagebird": dict(time="2:00 PM", night=False,
   scene="You clock in for a double. Tonight you'll know what it paid, overtime and all, before the payslip does.",
   headline="Payday shouldn't be a surprise.",
   before=["Adding up shifts on your phone's calculator", "Wondering whether the overtime was paid right", "Screenshots of the schedule as your only record"],
   now=["Your pay adds up as you clock out", "Regular, overtime and double time, each on its own line", "A timesheet you can hand to payroll (Pro)"],
   moments=[("When the payslip looks short", "Pick the dates and see exactly which hours were overtime, so you know what to ask about."),
            ("After a night shift", "A shift past midnight counts as one shift, even on a daylight saving night."),
            ("Working two jobs", "Each job keeps its own rate and overtime rules (Pro).")]),
 "housetally": dict(time="7:30 PM", night=False,
   scene="The new TV is finally out of the box. Snap it, the receipt and the serial number, and it's filed in the living room before the cardboard hits the recycling.",
   headline="If the worst happens, you'll have the list.",
   before=["A shoebox of receipts you hope you kept", "Not knowing which warranty already ran out", "Trying to remember everything you owned after a loss"],
   now=["Every item in its room, with its photo and receipt", "Warranties counting down, the ones ending soonest first", "A claim-ready report with photos and receipts (Pro)"],
   moments=[("Something stops working", "Check the Warranties tab before you pay for a repair."),
            ("Moving house", "Walk room by room and know what should arrive at the other end."),
            ("Calling your insurer", "Send one report with every item, its value, photos and receipts (Pro).")]),
 "tipwell": dict(time="11:40 PM", night=True,
   scene="The last table has gone. You count the cash in your apron, and for once you know what tonight really paid per hour.",
   headline="Know what tonight really paid.",
   before=["Napkin math at the end of a shift", "Forgetting what you tipped out to the bar", "No idea which nights are worth picking up"],
   now=["Take-home and real hourly rate, every single shift", "Tip-out worked out from your own rule", "The night of the week that pays best, right there"],
   moments=[("Offered an extra shift", "See what that night usually pays before you say yes."),
            ("Tax time", "A set-aside as you go, and a PDF or CSV of the year for your accountant (Pro)."),
            ("Changing restaurants", "Archive the old job and keep every shift it had.")]),
 "stashbird": dict(time="3:10 AM", night=True,
   scene="One free hand and one sleepy brain. Tap start, tap stop, type two numbers, and go back to bed.",
   headline="Made for one free hand at 3 AM.",
   before=["Marker on freezer bags, smudged by the ice", "Doing the math on when the next pump is due", "Digging past new bags to find the oldest"],
   now=["One tap to start, and the timer keeps going if the app closes", "Your next pump counted from when you stopped", "Use next keeps the oldest bag at the top"],
   moments=[("Going back to work", "See how many days of bottles your stash covers."),
            ("Daycare asks for a log", "Send a PDF of any date range, each side and daily totals (Pro)."),
            ("The 3 AM session", "A gentle dark mode, big buttons and very few words.")]),
}
ORDER = ["glowshelf", "wrenchnote", "wagebird", "housetally", "tipwell", "stashbird"]
