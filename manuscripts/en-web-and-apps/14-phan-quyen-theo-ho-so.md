**Output.** Build a table of who may perform which action on Mộc library records, then use fake data to test each decision on the server. This lesson connects to the [W11](11-dat-cho-dung-cho.md) records and the data retention table in [L13](../en-reading-vietnamese-law/13-luu-giu-va-xoa-du-lieu.html).

## W14.01 · Separate identity, action and scope

Logging in tells the server who the user is. Authorisation checks whether that person may do a specific thing on the selected record. A customer can view their own bookings. A coordinator can change the time of an active booking at the branch they are assigned to. A finance officer sees enough information to process refunds within their job scope. Permission to change times does not automatically grant permission to approve refunds. Use roles to express responsibilities, then add attributes of the subject, the resource and the context to limit the scope correctly. [NIST SP 800-162, attribute-based access control](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) · [NIST CSF, least privilege and separation of duties](https://csrc.nist.gov/projects/cybersecurity-framework/filters)

| Action | Who may perform it in the classroom model | Extra conditions |
|---|---|---|
| View personal booking | The customer who owns the booking | Return only the fields the customer needs |
| Change a booking's time | A coordinator at the same branch | Booking not closed and the new time has space |
| Request a refund | A coordinator at the same branch | A linked transaction and a reason exist |
| Approve a refund | The finance officer responsible for the branch | Approver differs from requester |
| View summary reports | People with a reporting duty | Only the granted aggregate level |

## W14.02 · Check on the real data path

Permissions must be decided on the server. From the session, take the identity and the scope currently in effect. Look up the record within the permitted scope, check the business state, then apply exactly that action. When a rule requires separating request and approval, read the requester from the task actually stored. Role or branch codes coming from a form only help choose the UI. Use state within the same transaction when concurrency could change the result, for example two people handling the same refund request.

PDF downloads, report exports, bulk actions and background jobs must follow the same principle. Check each object in a batch, and state clearly whether the transaction is all-or-nothing or returns a result per row. Record who acted, the action, the record ID, the decision and a sufficient reason; keep sensitive data out of ordinary logs. Some fields are only needed at the payment step, so limit the fields returned too, not just the permission to see the page.

The example below covers only the approval decision. `session` comes from the permission data currently in effect; `request` is read by the server from the refund ledger. After permission is granted, the update must still keep its state condition and apply its effect once.

```python
def can_approve_refund(session, request):
    if not session or not request:
        return False
    branch = request["branch_id"]
    return (
        branch in session["finance_branch_ids"]
        and session["account_id"] != request["proposed_by"]
        and request["status"] == "pending_approval"
    )
```

Approval rules may also need an amount threshold and a second-level approval according to policy. Write each requirement as a condition with a source of facts, and test the failure cases before integrating.

## W14.03 · Build test cases from the permission matrix

Use branches A and B, two customers, one coordinator at each branch and one account with two roles. Each action has at least one allowed case, one out-of-scope case and one wrong-state case. If permissions change between the first request and a resend, enforce the current policy before returning data. See [W06 on resend results](06-thao-tac-lap.md). Separately test document download permission and the result when a session expires.

### Exercise W14-E1 · Right role, wrong branch

Coordinator A changes the time of a booking belonging to branch B. The UI shows a change-time button. What should the business outcome be?

<details>
<summary>Solution W14-E1</summary>

The server rejects the update because the scope does not match. No schedule change or new hold is written. Log the decision according to the logging rules. Then test a user from the correct branch with a booking in the same state to get a matching allowed case.

</details>

### Exercise W14-E2 · One account with two roles

One person has both the coordinator role and finance responsibility and has created a refund request. That person clicks approve. What do you check?

<details>
<summary>Solution W14-E2</summary>

Compare the approver's identity with the requester recorded in the file. Reject, even though the account holds both roles. Only a different finance officer with the right scope can act, if the other conditions are met. Check that nothing has taken effect in the refund ledger after the rejection.

</details>

### Exercise W14-E3 · Report download and an old session

A person has moved out of the reporting group but still has the old tab and download link. Write two test cases to run.

<details>
<summary>Solution W14-E3</summary>

Try to download with the revoked permission and confirm the server does not send the report. Try an account that still has permission and check it receives only the granted aggregate level. Also review locally stored data or cached responses as in [W10](10-bo-nho-dem-http.md). An already open tab grants no new permission.

</details>
