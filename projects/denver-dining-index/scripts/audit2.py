import sys
R=[
("Among workers on steady jobs, 18% to 21% turned over each quarter from 2016 to 2019; in 2025 it was 14.4%, the lowest of the six metro counties.",
 "Among workers on steady jobs, about 18% turned over each quarter before COVID, from 2016 to 2019. From January to September 2025 it was 14.4%, the lowest of the six metro counties; Arapahoe was next at 14.8%."),
("about 43,300 hires in 2025 against 64,000 in 2019, a third fewer.",
 "about 43,300 hires in 2025 against 64,000 in 2019, both full years, a third fewer."),
("averaged across the year's quarters; 2025 covers January to September.",
 "averaged across the year's quarters. 2019 covers January to September, because the fourth-quarter figure counts the March 2020 COVID layoffs; 2025 also covers January to September."),
("[2019,20.7]","[2019,18.0]"),
("There is no Denver-only wholesale price; beef and seafood trade on national markets. Denver's grocery prices are the local check, and they rose 24% from 2019 to 2025, less than the U.S. average of 30%. Denver menu prices rose 45%. So food costs alone don't explain Denver's menu inflation; payroll climbing from 39% to 46% of sales points to labor.",
 "There is no Denver-only wholesale price. Restaurants buy beef, seafood and most other food on national markets, so food costs rise about as fast in Denver as anywhere else. Denver's overall inflation from 2019 to 2025 (25.5%) roughly matched the U.S. (25.9%), yet Denver menu prices rose 45%, well above the U.S. average. Food costs can't explain that gap; payroll climbing from 39% to 46% of sales points to labor."),
("<li><b>Denver groceries:</b> BLS CPI food at home, Denver-Aurora-Lakewood and U.S., annual averages.</li>",
 "<li><b>Denver inflation:</b> BLS CPI all items, Denver-Aurora-Lakewood and U.S., annual averages.</li>"),
]
for f in sys.argv[1:]:
    s=open(f).read(); n=0
    for a,b in R:
        if a in s: s=s.replace(a,b); n+=1
    open(f,'w').write(s); print(f,n)
