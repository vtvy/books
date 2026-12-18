The person in charge of the email integration is leaving the project on the 15th. The API key for the email service is used in three components: the web server, the notification job and the reporting tool. The team must rotate the key before that date without interrupting email delivery. Safe key rotation needs an overlap period: the new key goes into use first, and the old key is revoked only when there is evidence that nothing still uses it. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## Build an inventory before rotating

Each secret has one row in the inventory: name, storage location, components that use it, owner, permissions and expiry date. The owner must be a team or a role, not an individual who is about to leave. If the provider allows it, create the new key with the narrowest permissions that are enough, for example sending email only, without account management.

The order has five steps. Create the new key K2. Put K2 in the secrets store. Redeploy each component so it reads K2. Watch the provider's logs until K1 is no longer used for an agreed observation period. Revoke K1. If the provider logs usage per key, the query can look like this:

```sql
SELECT key_id, client_ip, user_agent, count(*) AS uses, max(used_at) AS last_used
FROM provider_key_usage
WHERE key_id = 'K1' AND used_at >= now() - interval '24 hours'
GROUP BY key_id, client_ip, user_agent
ORDER BY last_used DESC
```

## The overlap period

Suppose the web server is redeployed at 09:00 on the 12th, the notification job at 14:00, and the reporting tool runs only once a night at 02:00. The reporting tool does not read K2 until its 02:00 run on the 13th. The 24-hour observation period starts after that run and ends at 02:00 on the 14th, before the owner's leaving date. The team still has one day in reserve if it finds another place that uses K1.

### Exercise W21-E1 · Revoking early

Someone revokes K1 at 15:00 on the 12th because the web server and the notification job already use K2. What happens?

<details>
<summary>Solution W21-E1</summary>

The reporting tool's 02:00 run on the 13th still uses K1 and is rejected. The failure only shows up at night. The inventory must record the run schedule of every component, and the observation period must cover at least one cycle of the least frequently run component.

</details>

### Exercise W21-E2 · A fourth user

After 02:00 on the 13th, the logs still show 6 uses of K1 per hour from an IP address that is not in the inventory. What next?

<details>
<summary>Solution W21-E2</summary>

Do not revoke K1 yet. Find the source of the IP address and user agent: a test environment, a personal machine or an unknown party. If it is a stranger using a leaked key, revoke immediately and accept a controlled interruption. If it is an internal component that was missed, add it to the inventory and move it to K2.

</details>

### Exercise W21-E3 · A personal token in CI

The CI pipeline pushes releases with the personal token of the person who is leaving. How do you change this?

<details>
<summary>Solution W21-E3</summary>

Create a machine identity or a service account that belongs to the team, with only the permissions needed for releases. Update CI, run a test release, then revoke the personal token. If you lock the leaver's account before switching, the pipeline will stop at the next release.

</details>
