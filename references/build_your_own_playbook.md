# Build a playbook for your own niche

Optional. The bundled playbook comes from education founders. If your field is different, check what works there.

1. **Pick 15 to 35 people** your readers already follow. Mix sizes. List them in `profiles.csv` in your data folder:

   ```csv
   group,name,linkedin_url
   founder,Example Person,https://www.linkedin.com/in/example-person/
   ```

2. **Collect their recent public posts** as JSON, about 50 each. Use a source you are allowed to use: LinkedIn restricts automated collection, so check its terms and the law where you live. The script reads a list of posts with these fields:

   | Field | Meaning |
   |---|---|
   | `id`, `content`, `linkedinUrl` | the post |
   | `query.targetUrl` | the profile URL it came from |
   | `postedAt.date` | ISO date |
   | `engagement.likes`, `.comments`, `.shares` | counts |
   | `postImages`, `postVideo`, `document`, `article`, `repost` | present when the post has one |

3. **Rank them:**

   ```
   python scripts/build_dataset.py <posts.json> <profiles.csv> <output folder>
   ```

   It keeps the top 30% of posts per author and prints how often each length and format made that group. Choose an output folder outside any repository.

4. **Ask Claude to read `top30_posts.csv`** and write `playbook.md` in your data folder with the same sections as the bundled one: length, format, topics, hook types, body patterns, what underperformed.

The collected posts belong to the people who wrote them. Study the patterns, never copy sentences, and don't publish or commit the dataset.
