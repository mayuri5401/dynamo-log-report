# Log Report Task

An Apache Combined Log Format access log is available at `/app/access.log`.
Parse it and write a JSON summary to `/app/out.json`.

## Success Criteria

1. Read and parse `/app/access.log`. Every line matching the Apache Combined
   Log Format counts as one request; malformed lines are ignored.

2. Count the **total number of requests** (parsed lines).

3. Count the number of **unique client IP addresses** across all parsed lines.

4. Identify the **top path**: the single URL path that appears most often in
   the parsed requests. If there is a tie, either tied path is accepted.

5. Write the results to `/app/out.json` as a JSON object with exactly these
   three keys and no others:

   ```json
   {
     "total_requests": <integer>,
     "unique_ips":     <integer>,
     "top_path":       "<string>"
   }
   ```

   The file must be valid JSON. Any other format, file name, or location will
   not be accepted.
