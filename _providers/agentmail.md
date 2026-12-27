---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 67.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: AgentMail Agentic Access
  operation_count: 158
  slug: agentmail-agentic-access
  summary_line: 158 operations · 73 acting
api_count: 1
apis:
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The agent API from AgentMail — 2 operation(s) for agent.
  name: AgentMail Agent API
  phrasing_intents:
  - id: agent_signUp
    intent: Sign up an agent organization with an inbox
    question: How do I create a new agent organization with an inbox and API key?
  - id: agent_attachHuman
    intent: Attach a human to an unverified agent
    question: How do I attach a human to an agent organization that was signed up without one?
  - id: agent_verify
    intent: Verify an agent organization with an OTP
    question: How do I verify my agent organization after signing up?
  phrasing_ops: 3
  slug: agentmail-agent-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The api-keys API from AgentMail — 2 operation(s) for api-keys.
  name: AgentMail API Keys API
  phrasing_intents:
  - id: apiKeys_list
    intent: List API keys
    question: Which API keys have I created?
  - id: apiKeys_create
    intent: Create an API key
    question: How do I generate a new bearer API key?
  - id: apiKeys_get
    intent: Get an API key
    question: What permissions does a particular API key have?
  - id: apiKeys_update
    intent: Rename or change an API key's permissions
    question: Can I rename an existing API key?
  - id: apiKeys_delete
    intent: Delete an API key
    question: How do I revoke an active API key?
  phrasing_ops: 5
  slug: agentmail-api-keys-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The auth API from AgentMail — 1 operation(s) for auth.
  name: AgentMail Auth API
  phrasing_intents:
  - id: auth_me
    intent: Identify the authenticated credential
    question: Which organization, pod or inbox does my API key belong to?
  phrasing_ops: 1
  slug: agentmail-auth-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The domains API from AgentMail — 4 operation(s) for domains.
  name: AgentMail Domains API
  phrasing_intents:
  - id: domains_list
    intent: List my domains
    question: Which domains have I added to AgentMail?
  - id: domains_create
    intent: Add a domain
    question: How do I add a new domain for sending and receiving email?
  - id: domains_get
    intent: Get a domain
    question: What records does a particular domain have?
  - id: domains_update
    intent: Update a domain
    question: How do I turn off inbound email for a domain?
  - id: domains_delete
    intent: Delete a domain
    question: How do I remove a domain I no longer use?
  - id: domains_getZoneFile
    intent: Get a domain's DNS zone file
    question: What DNS records does a domain need to send email?
  - id: domains_verify
    intent: Verify a domain
    question: How do I verify a domain I just added?
  - id: domains_getSetupLink
    intent: Get a DNS setup link for a domain
    question: Can I get a one-click link to add the DNS records for a domain?
  phrasing_ops: 8
  slug: agentmail-domains-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The drafts API from AgentMail — 3 operation(s) for drafts.
  name: AgentMail Drafts API
  phrasing_intents:
  - id: drafts_list
    intent: List draft messages
    question: Which draft messages have I saved?
  - id: drafts_get
    intent: Get a draft message
    question: How do I read the content of one draft?
  - id: drafts_getAttachment
    intent: Get an attachment from a draft
    question: How do I download an attachment that's part of a draft?
  phrasing_ops: 3
  slug: agentmail-drafts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > api-keys API from AgentMail — 2 operation(s) for inboxes > api-keys.
  name: AgentMail inboxes > api-keys API
  phrasing_intents:
  - id: inboxes_apiKeys_list
    intent: List an inbox's API keys
    question: Which API keys exist for my inbox?
  - id: inboxes_apiKeys_create
    intent: Create an API key for an inbox
    question: How do I generate a new API key for an inbox?
  - id: inboxes_apiKeys_update
    intent: Rename or change an inbox API key's permissions
    question: Can I rename an existing API key?
  - id: inboxes_apiKeys_delete
    intent: Delete an API key from an inbox
    question: Can I revoke an API key from an inbox?
  phrasing_ops: 4
  slug: agentmail-inboxes-api-keys-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes API from AgentMail — 2 operation(s) for inboxes.
  name: AgentMail Inboxes API
  phrasing_intents:
  - id: inboxes_list
    intent: List agent mailboxes
    question: Which agent mailboxes exist in my organization?
  - id: inboxes_create
    intent: Create an agent mailbox
    question: How do I create a new agent mailbox for my support team?
  - id: inboxes_search
    intent: Search agent mailboxes
    question: How do I find an agent mailbox by its address or display name?
  - id: inboxes_get
    intent: Get an agent mailbox
    question: What are the details of one agent mailbox?
  - id: inboxes_update
    intent: Update an agent mailbox
    question: How do I rename an existing agent mailbox?
  - id: inboxes_delete
    intent: Delete an agent mailbox
    question: How do I delete an agent mailbox I no longer need?
  - id: inboxes_authorize
    intent: Authorize a pending sign-in for an inbox
    question: How do I accept a pending AgentID sign-in for an inbox?
  phrasing_ops: 7
  slug: agentmail-inboxes-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > drafts API from AgentMail — 4 operation(s) for inboxes > drafts.
  name: AgentMail inboxes > drafts API
  phrasing_intents:
  - id: inboxes_drafts_list
    intent: List drafts in an inbox
    question: What drafts are sitting in my inbox?
  - id: inboxes_drafts_create
    intent: Create a draft
    question: How do I start a new draft in an inbox?
  - id: inboxes_drafts_get
    intent: Get a draft
    question: What recipients and subject does a specific draft have?
  - id: inboxes_drafts_update
    intent: Edit a draft
    question: Can I change the subject or body of a draft?
  - id: inboxes_drafts_delete
    intent: Delete a draft
    question: How do I delete a draft I no longer need?
  - id: inboxes_drafts_getAttachment
    intent: Get an attachment on a draft
    question: Can I download an attachment that is part of a draft?
  - id: inboxes_drafts_send
    intent: Send a draft
    question: How do I send a draft I've been working on?
  phrasing_ops: 7
  slug: agentmail-inboxes-drafts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > events API from AgentMail — 1 operation(s) for inboxes > events.
  name: AgentMail inboxes > events API
  phrasing_intents:
  - id: inboxes_events_list
    intent: List label change events for an inbox
    question: How do I see which labels were changed on an inbox?
  phrasing_ops: 1
  slug: agentmail-inboxes-events-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > lists API from AgentMail — 2 operation(s) for inboxes > lists.
  name: AgentMail inboxes > lists API
  phrasing_intents:
  - id: inboxes_lists_list
    intent: List entries in an inbox list
    question: Which emails are on a block or allow list in an inbox?
  - id: inboxes_lists_create
    intent: Add an email or domain to an inbox list
    question: How do I block a sender's email address in an inbox?
  - id: inboxes_lists_get
    intent: Get an entry on an inbox list
    question: Is a particular email address on an inbox's block list?
  - id: inboxes_lists_delete
    intent: Remove an email or domain from an inbox list
    question: How do I unblock a sender's email address in an inbox?
  phrasing_ops: 4
  slug: agentmail-inboxes-lists-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > messages API from AgentMail — 11 operation(s) for inboxes > messages.
  name: AgentMail inboxes > messages API
  phrasing_intents:
  - id: inboxes_messages_list
    intent: List messages in an inbox
    question: How do I see all the messages in an inbox?
  - id: inboxes_messages_search
    intent: Search an inbox's messages
    question: How do I search an inbox's messages by sender, recipient or subject?
  - id: inboxes_messages_get
    intent: Get a message in an inbox
    question: How do I fetch one message from an inbox by its ID?
  - id: inboxes_messages_update
    intent: Label a message in an inbox
    question: How do I mark a message in an inbox as read or unread?
  - id: inboxes_messages_delete
    intent: Delete a message from an inbox
    question: How do I permanently delete a message from an inbox?
  - id: inboxes_messages_createAgentArmorFeedback
    intent: Rate Agent Armor's verdict on a message
    question: How do I tell Agent Armor whether its verdict on a message was right?
  - id: inboxes_messages_releaseAgentArmorMessage
    intent: Release a message Agent Armor held for review
    question: How do I release a message that Agent Armor held for review?
  - id: inboxes_messages_batchGet
    intent: Fetch metadata for many messages at once
    question: How do I fetch metadata for up to 500 messages in one request?
  phrasing_ops: 15
  slug: agentmail-inboxes-messages-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > metrics API from AgentMail — 2 operation(s) for inboxes > metrics.
  name: AgentMail inboxes > metrics API
  phrasing_intents:
  - id: inboxes_metrics_queryEvents
    intent: Count email events over time
    question: How many emails sent, delivered or bounced from my inbox in the last 24 hours?
  - id: inboxes_metrics_queryUsage
    intent: Get cumulative inbox usage
    question: How many messages and threads has my inbox received?
  - id: inboxes_metrics_queryRates
    intent: Get rolling bounce and complaint rates
    question: What is the bounce rate for my inbox over the last day?
  phrasing_ops: 3
  slug: agentmail-inboxes-metrics-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > threads API from AgentMail — 4 operation(s) for inboxes > threads.
  name: AgentMail inboxes > threads API
  phrasing_intents:
  - id: inboxes_threads_list
    intent: List threads in an inbox
    question: How do I see all the email threads in an inbox?
  - id: inboxes_threads_search
    intent: Search an inbox's threads by text
    question: How do I search an inbox's threads for a word in the subject or body?
  - id: inboxes_threads_get
    intent: Get a thread and its messages
    question: How do I read the messages in one email thread?
  - id: inboxes_threads_update
    intent: Label an email thread
    question: How do I mark an email thread as read or unread?
  - id: inboxes_threads_delete
    intent: Permanently delete a thread
    question: How do I permanently delete an email thread and all its messages?
  - id: inboxes_threads_getAttachment
    intent: Download an attachment from a thread
    question: How do I download an attachment that came in an email thread?
  phrasing_ops: 6
  slug: agentmail-inboxes-threads-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > webhooks API from AgentMail — 2 operation(s) for inboxes > webhooks.
  name: AgentMail inboxes > webhooks API
  phrasing_intents:
  - id: inboxes_webhooks_list
    intent: List an inbox's webhooks
    question: Which webhooks are set up on my inbox?
  - id: inboxes_webhooks_create
    intent: Create a webhook on an inbox
    question: How do I get messages delivered to my endpoint as they arrive?
  - id: inboxes_webhooks_get
    intent: Get an inbox webhook
    question: What URL and event types does a particular webhook use?
  - id: inboxes_webhooks_update
    intent: Update an inbox webhook's event types
    question: Can I change which events a webhook receives?
  - id: inboxes_webhooks_delete
    intent: Delete an inbox webhook
    question: How do I stop an inbox webhook from receiving events?
  - id: inboxes_webhooks_getHeaders
    intent: List an inbox webhook's custom headers
    question: Which custom headers are included with deliveries to a webhook?
  - id: inboxes_webhooks_updateHeaders
    intent: Set or remove an inbox webhook's custom headers
    question: Can I add custom headers to webhook deliveries?
  phrasing_ops: 7
  slug: agentmail-inboxes-webhooks-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The lists API from AgentMail — 2 operation(s) for lists.
  name: AgentMail Lists API
  phrasing_intents:
  - id: lists_list
    intent: List entries on a block list
    question: Which emails or domains are on my block list?
  - id: lists_create
    intent: Add an email or domain to a block list
    question: How do I block an email address from sending to my mailbox?
  - id: lists_get
    intent: Get an entry on a block list
    question: Is a particular email on my block list?
  - id: lists_delete
    intent: Remove an email or domain from a block list
    question: How do I unblock an email address?
  phrasing_ops: 4
  slug: agentmail-lists-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The metrics API from AgentMail — 2 operation(s) for metrics.
  name: AgentMail Metrics API
  phrasing_intents:
  - id: metrics_queryEvents
    intent: Count email events over time
    question: How many emails bounced or were delivered in the last 24 hours?
  - id: metrics_queryUsage
    intent: Get cumulative usage totals
    question: What is my organization's cumulative usage over time?
  - id: metrics_queryRates
    intent: Get rolling bounce and complaint rates
    question: What is my rolling bounce rate over the last 24 hours?
  phrasing_ops: 3
  slug: agentmail-metrics-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The organizations API from AgentMail — 1 operation(s) for organizations.
  name: AgentMail Organizations API
  phrasing_intents:
  - id: organizations_get
    intent: Get my organization's usage and billing
    question: What are my organization's usage limits and counts?
  - id: organizations_getLabs
    intent: Check whether my organization is in Labs
    question: Is my organization currently in AgentMail Labs?
  - id: organizations_joinLabs
    intent: Join AgentMail Labs for the organization
    question: How do I turn on every Labs feature for all inboxes at once?
  phrasing_ops: 3
  slug: agentmail-organizations-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > api-keys API from AgentMail — 2 operation(s) for pods > api-keys.
  name: AgentMail pods > api-keys API
  phrasing_intents:
  - id: pods_apiKeys_list
    intent: List a pod's API keys
    question: Which API keys exist for my pod?
  - id: pods_apiKeys_create
    intent: Create an API key for a pod
    question: How do I generate a new API key for a pod?
  - id: pods_apiKeys_update
    intent: Rename or change a pod's API key
    question: Can I rename an API key on a pod?
  - id: pods_apiKeys_delete
    intent: Delete an API key from a pod
    question: Can I revoke an API key from a pod?
  phrasing_ops: 4
  slug: agentmail-pods-api-keys-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods API from AgentMail — 2 operation(s) for pods.
  name: AgentMail Pods API
  phrasing_intents:
  - id: pods_list
    intent: List my reference pods
    question: Which reference pods do I have set up?
  - id: pods_create
    intent: Create a reference pod
    question: How do I create a reference pod for a client?
  - id: pods_get
    intent: Get a reference pod
    question: What details are stored on one of my reference pods?
  - id: pods_delete
    intent: Delete a reference pod
    question: How do I delete a reference pod I no longer use?
  phrasing_ops: 4
  slug: agentmail-pods-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > domains API from AgentMail — 4 operation(s) for pods > domains.
  name: AgentMail pods > domains API
  phrasing_intents:
  - id: pods_domains_list
    intent: List a pod's domains
    question: Which domains are registered on my pod?
  - id: pods_domains_create
    intent: Register a domain on a pod
    question: How do I register a new domain on my pod?
  - id: pods_domains_get
    intent: Get a domain's details
    question: What are the settings of one domain on my pod?
  - id: pods_domains_update
    intent: Update a domain's settings
    question: How do I turn off inbound email for a domain?
  - id: pods_domains_delete
    intent: Delete a domain from a pod
    question: How do I remove a domain from my pod?
  - id: pods_domains_getZoneFile
    intent: Get a domain's DNS zone file
    question: What DNS records does a domain need to verify?
  - id: pods_domains_verify
    intent: Verify a domain
    question: How do I verify a domain I just registered?
  phrasing_ops: 7
  slug: agentmail-pods-domains-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > drafts API from AgentMail — 3 operation(s) for pods > drafts.
  name: AgentMail pods > drafts API
  phrasing_intents:
  - id: pods_drafts_list
    intent: List a pod's draft messages
    question: What draft messages are waiting in a pod?
  - id: pods_drafts_get
    intent: Get a draft message
    question: How do I read one draft message in a pod?
  - id: pods_drafts_getAttachment
    intent: Download an attachment from a draft
    question: How do I download an attachment that's part of a draft?
  phrasing_ops: 3
  slug: agentmail-pods-drafts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > inboxes API from AgentMail — 2 operation(s) for pods > inboxes.
  name: AgentMail pods > inboxes API
  phrasing_intents:
  - id: pods_inboxes_list
    intent: List inboxes in a pod
    question: Which agent inboxes exist in my pod?
  - id: pods_inboxes_create
    intent: Create an agent inbox
    question: How do I create a new agent inbox for my pod?
  - id: pods_inboxes_search
    intent: Search inboxes by address or display name
    question: How do I find an agent inbox by its address or display name?
  - id: pods_inboxes_get
    intent: Get an inbox
    question: What status and metadata does a specific inbox have?
  - id: pods_inboxes_update
    intent: Update an inbox's status or metadata
    question: How do I pause an inbox so it stops sending and receiving?
  - id: pods_inboxes_delete
    intent: Delete an inbox
    question: How do I delete an agent inbox?
  phrasing_ops: 6
  slug: agentmail-pods-inboxes-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > lists API from AgentMail — 2 operation(s) for pods > lists.
  name: AgentMail pods > lists API
  phrasing_intents:
  - id: pods_lists_list
    intent: List entries in a pod list
    question: What addresses are on a pod's block or allow list?
  - id: pods_lists_create
    intent: Add an address to a pod list
    question: How do I add an email to a pod's block list?
  - id: pods_lists_get
    intent: Get an entry on a pod list
    question: Is a particular address on a pod's block or allow list?
  - id: pods_lists_delete
    intent: Remove an address from a pod list
    question: How do I remove an email from a pod's block list?
  phrasing_ops: 4
  slug: agentmail-pods-lists-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > metrics API from AgentMail — 2 operation(s) for pods > metrics.
  name: AgentMail pods > metrics API
  phrasing_intents:
  - id: pods_metrics_queryEvents
    intent: Count email events for a pod
    question: How many emails sent, delivered or bounced from a pod in the last 24 hours?
  - id: pods_metrics_queryUsage
    intent: Get cumulative usage for a pod
    question: What is the cumulative usage of a pod over time?
  - id: pods_metrics_queryRates
    intent: Get rolling bounce and complaint rates for a pod
    question: What is the rolling bounce rate for a pod over the last day?
  phrasing_ops: 3
  slug: agentmail-pods-metrics-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > threads API from AgentMail — 4 operation(s) for pods > threads.
  name: AgentMail pods > threads API
  phrasing_intents:
  - id: pods_threads_list
    intent: List threads in a pod
    question: Which threads are in my pod, most recent first?
  - id: pods_threads_search
    intent: Search a pod's threads by text
    question: How do I find a thread in my pod by its subject or body text?
  - id: pods_threads_get
    intent: Get a thread and its messages
    question: What are the messages in a particular thread?
  - id: pods_threads_update
    intent: Label a thread
    question: How do I add or remove labels on a thread?
  - id: pods_threads_delete
    intent: Delete a thread and its messages
    question: How do I permanently delete a thread and everything in it?
  - id: pods_threads_getAttachment
    intent: Download an attachment from a thread
    question: How do I download a file attached to a thread?
  phrasing_ops: 6
  slug: agentmail-pods-threads-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > webhooks API from AgentMail — 2 operation(s) for pods > webhooks.
  name: AgentMail pods > webhooks API
  phrasing_intents:
  - id: pods_webhooks_list
    intent: List a pod's webhooks
    question: Which webhooks are configured on my pod?
  - id: pods_webhooks_create
    intent: Create a webhook on a pod
    question: How do I get pod events delivered to my own endpoint?
  - id: pods_webhooks_get
    intent: Get a pod webhook
    question: What URL and event types does a pod webhook have?
  - id: pods_webhooks_update
    intent: Update a pod webhook
    question: Can I add inboxes to an existing pod webhook?
  - id: pods_webhooks_delete
    intent: Delete a pod webhook
    question: How do I stop a pod from sending events to my endpoint?
  - id: pods_webhooks_getHeaders
    intent: List a pod webhook's custom headers
    question: Which custom headers are included with deliveries to my pod webhook?
  - id: pods_webhooks_updateHeaders
    intent: Set or remove a pod webhook's custom headers
    question: How do I add custom headers to events sent to my pod webhook?
  phrasing_ops: 7
  slug: agentmail-pods-webhooks-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The threads API from AgentMail — 4 operation(s) for threads.
  name: AgentMail Threads API
  phrasing_intents:
  - id: threads_list
    intent: List message threads
    question: Which message threads have I received from a particular sender?
  - id: threads_search
    intent: Search message threads
    question: How do I find a message thread by its subject or body text?
  - id: threads_get
    intent: Get a message thread
    question: What messages are in one particular thread?
  - id: threads_update
    intent: Label a message thread
    question: How do I label a thread so I can find it later?
  - id: threads_delete
    intent: Delete a message thread
    question: How do I permanently delete a thread and all its messages?
  - id: threads_getAttachment
    intent: Download an attachment from a thread
    question: How do I download an attachment that came in a message thread?
  phrasing_ops: 6
  slug: agentmail-threads-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The webhooks API from AgentMail — 2 operation(s) for webhooks.
  name: AgentMail Webhooks API
  phrasing_intents:
  - id: webhooks_list
    intent: List webhooks
    question: Which webhooks are set up for my inbox?
  - id: webhooks_create
    intent: Create a webhook
    question: How do I get AgentMail to send events to my endpoint?
  - id: webhooks_get
    intent: Get a webhook
    question: What URL and event types does a specific webhook use?
  - id: webhooks_update
    intent: Update a webhook's subscriptions
    question: How do I start a webhook sending events for a new inbox?
  - id: webhooks_delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: webhooks_getHeaders
    intent: List a webhook's custom headers
    question: Which custom HTTP headers are included with deliveries to a webhook?
  - id: webhooks_updateHeaders
    intent: Set or remove a webhook's custom headers
    question: How do I add a custom header to webhook deliveries?
  phrasing_ops: 7
  slug: agentmail-webhooks-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The API Reference API from AgentMail — 0 operation(s) for api reference.
  name: AgentMail API Reference API
  slug: agentmail-api-reference-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The accounts API from AgentMail — 3 operation(s) for accounts.
  name: AgentMail Accounts API
  phrasing_intents:
  - id: accounts_list
    intent: List accounts across apps
    question: Which accounts exist across all apps for my API key?
  - id: accounts_get
    intent: Get one account
    question: How do I look up a single account by ID?
  - id: accounts_update
    intent: Enable or disable an account
    question: How do I stop an inbox from signing in at an app again?
  phrasing_ops: 3
  slug: agentmail-accounts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The apps API from AgentMail — 5 operation(s) for apps.
  name: AgentMail Apps API
  phrasing_intents:
  - id: apps_list
    intent: List apps in the catalog
    question: Which apps are most popular in the catalog?
  - id: apps_search
    intent: Search apps by name prefix
    question: How do I find an app whose name starts with a word?
  - id: apps_get
    intent: Get an app's catalog entry
    question: What does the catalog say about a particular app?
  - id: apps_listAccounts
    intent: List accounts at an app
    question: Which accounts have signed in to an app?
  - id: apps_connect
    intent: Connect an inbox to an app
    question: How do I sign an inbox in to an app?
  phrasing_ops: 5
  slug: agentmail-apps-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > accounts API from AgentMail — 2 operation(s) for inboxes > accounts.
  name: AgentMail inboxes > accounts API
  phrasing_intents:
  - id: inboxes_accounts_list
    intent: List accounts held by an inbox
    question: Which email accounts does an inbox hold across all apps?
  - id: inboxes_accounts_get
    intent: Get one account held by an inbox
    question: Can I fetch a single account from an inbox?
  phrasing_ops: 2
  slug: agentmail-inboxes-accounts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > calendar API from AgentMail — 6 operation(s) for inboxes > calendar.
  name: AgentMail inboxes > calendar API
  phrasing_intents:
  - id: inboxes_calendar_get
    intent: Get an inbox's calendar
    question: What time zone does an inbox's calendar use?
  - id: inboxes_calendar_update
    intent: Change an inbox's calendar time zone
    question: How do I change the default time zone of an inbox's calendar?
  - id: inboxes_calendar_listEvents
    intent: List events on an inbox's calendar
    question: Which events are on an inbox's calendar?
  - id: inboxes_calendar_createEvent
    intent: Create an event on an inbox's calendar
    question: How do I schedule a meeting on an inbox's calendar?
  - id: inboxes_calendar_getAgenda
    intent: Get the calendar agenda for an inbox
    question: What is on an inbox's calendar this week?
  - id: inboxes_calendar_getEvent
    intent: Get an event on an inbox's calendar
    question: What are the details of one event on an inbox's calendar?
  - id: inboxes_calendar_updateEvent
    intent: Update an event on an inbox's calendar
    question: How do I change the time of an event on an inbox's calendar?
  - id: inboxes_calendar_deleteEvent
    intent: Delete an event or cancel its dates
    question: How do I delete an event from an inbox's calendar?
  phrasing_ops: 10
  slug: agentmail-inboxes-calendar-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > files API from AgentMail — 3 operation(s) for inboxes > files.
  name: AgentMail inboxes > files API
  phrasing_intents:
  - id: inboxes_files_create
    intent: Start an upload to an inbox
    question: How do I upload a file into an inbox drive?
  - id: inboxes_files_list
    intent: List files in an inbox
    question: Which files are in my inbox drive?
  - id: inboxes_files_complete
    intent: Mark an uploaded file as ready
    question: How do I finish uploading a file so it can be downloaded?
  - id: inboxes_files_get
    intent: Get a file from an inbox
    question: How do I download a file from an inbox drive?
  - id: inboxes_files_delete
    intent: Delete a file from an inbox
    question: How do I delete a file from an inbox drive?
  phrasing_ops: 5
  slug: agentmail-inboxes-files-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The inboxes > webhooks > polling API from AgentMail — 2 operation(s) for inboxes > webhooks > polling.
  name: AgentMail inboxes > webhooks > polling API
  phrasing_intents:
  - id: inboxes_webhooks_polling_list
    intent: List polling webhooks for an inbox
    question: Which polling webhooks are configured on my inbox?
  - id: inboxes_webhooks_polling_create
    intent: Create a polling webhook for an inbox
    question: How do I get polling webhooks for my inbox?
  - id: inboxes_webhooks_polling_get
    intent: Get a polling webhook
    question: What event types does a specific polling webhook send?
  - id: inboxes_webhooks_polling_delete
    intent: Delete a polling webhook
    question: How do I stop an inbox from polling for events?
  phrasing_ops: 4
  slug: agentmail-inboxes-webhooks-polling-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > accounts API from AgentMail — 2 operation(s) for pods > accounts.
  name: AgentMail pods > accounts API
  phrasing_intents:
  - id: pods_accounts_list
    intent: List accounts in a pod
    question: Which email accounts are held by inboxes in my pod?
  - id: pods_accounts_get
    intent: Get one account in a pod
    question: What details are stored for a single account in my pod?
  phrasing_ops: 2
  slug: agentmail-pods-accounts-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The pods > webhooks > polling API from AgentMail — 2 operation(s) for pods > webhooks > polling.
  name: AgentMail pods > webhooks > polling API
  phrasing_intents:
  - id: pods_webhooks_polling_list
    intent: List polling webhooks for a pod
    question: Which polling webhooks are set up on my pod?
  - id: pods_webhooks_polling_create
    intent: Create a polling webhook for a pod
    question: How do I get a polling token for my agent?
  - id: pods_webhooks_polling_get
    intent: Get a polling webhook
    question: What event types does a specific polling webhook cover?
  - id: pods_webhooks_polling_delete
    intent: Delete a polling webhook
    question: How do I stop a polling webhook from sending events?
  phrasing_ops: 4
  slug: agentmail-pods-webhooks-polling-api
- baseURL: https://api.agentmail.to
  baseurl_source: declared
  description: The webhooks > polling API from AgentMail — 2 operation(s) for webhooks > polling.
  name: AgentMail webhooks > polling API
  phrasing_intents:
  - id: webhooks_polling_list
    intent: List polling webhooks
    question: Which polling webhooks has my agent created?
  - id: webhooks_polling_create
    intent: Create a polling webhook
    question: How does my agent poll for events instead of receiving them?
  - id: webhooks_polling_get
    intent: Get a polling webhook's token
    question: Where do I get the polling token for my webhook?
  - id: webhooks_polling_delete
    intent: Delete a polling webhook
    question: How do I stop my agent from polling for events?
  phrasing_ops: 4
  slug: agentmail-webhooks-polling-api
artifact_total: 174
asyncapis:
- description: ''
  name: Agentmail Webhooks
  slug: agentmail-webhooks
- description: ''
  name: API Reference
  slug: agentmail-websockets-asyncapi
collections:
- collection_type: open
  name: API Reference agent API
  slug: open-agentmail-agent-api
- collection_type: open
  name: API Reference agent api-keys API
  slug: open-agentmail-api-keys-api
- collection_type: open
  name: API Reference agent auth API
  slug: open-agentmail-auth-api
- collection_type: open
  name: API Reference agent domains API
  slug: open-agentmail-domains-api
- collection_type: open
  name: API Reference agent drafts API
  slug: open-agentmail-drafts-api
- collection_type: open
  name: API Reference agent inboxes > api-keys API
  slug: open-agentmail-inboxes-api-keys-api
- collection_type: open
  name: API Reference agent inboxes API
  slug: open-agentmail-inboxes-api
- collection_type: open
  name: API Reference agent inboxes > drafts API
  slug: open-agentmail-inboxes-drafts-api
- collection_type: open
  name: API Reference agent inboxes > events API
  slug: open-agentmail-inboxes-events-api
- collection_type: open
  name: API Reference agent inboxes > lists API
  slug: open-agentmail-inboxes-lists-api
- collection_type: open
  name: API Reference agent inboxes > messages API
  slug: open-agentmail-inboxes-messages-api
- collection_type: open
  name: API Reference agent inboxes > metrics API
  slug: open-agentmail-inboxes-metrics-api
- collection_type: open
  name: API Reference agent inboxes > threads API
  slug: open-agentmail-inboxes-threads-api
- collection_type: open
  name: API Reference agent inboxes > webhooks API
  slug: open-agentmail-inboxes-webhooks-api
- collection_type: open
  name: API Reference agent lists API
  slug: open-agentmail-lists-api
- collection_type: open
  name: API Reference agent metrics API
  slug: open-agentmail-metrics-api
- collection_type: open
  name: API Reference agent organizations API
  slug: open-agentmail-organizations-api
- collection_type: open
  name: API Reference agent pods > api-keys API
  slug: open-agentmail-pods-api-keys-api
- collection_type: open
  name: API Reference agent pods API
  slug: open-agentmail-pods-api
- collection_type: open
  name: API Reference agent pods > domains API
  slug: open-agentmail-pods-domains-api
- collection_type: open
  name: API Reference agent pods > drafts API
  slug: open-agentmail-pods-drafts-api
- collection_type: open
  name: API Reference agent pods > inboxes API
  slug: open-agentmail-pods-inboxes-api
- collection_type: open
  name: API Reference agent pods > lists API
  slug: open-agentmail-pods-lists-api
- collection_type: open
  name: API Reference agent pods > metrics API
  slug: open-agentmail-pods-metrics-api
- collection_type: open
  name: API Reference agent pods > threads API
  slug: open-agentmail-pods-threads-api
- collection_type: open
  name: API Reference agent pods > webhooks API
  slug: open-agentmail-pods-webhooks-api
- collection_type: open
  name: API Reference agent threads API
  slug: open-agentmail-threads-api
- collection_type: open
  name: API Reference agent webhooks API
  slug: open-agentmail-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/agentmail/finops/agentmail-finops.yml
  title: ''
  type: FinOps
  url: finops/agentmail-finops.yml
- group: design
  href: https://artifacts.apis.io/agentmail/rules/agentmail-rules.yml
  title: ''
  type: Spectral
  url: rules/agentmail-rules.yml
- group: design
  href: https://artifacts.apis.io/agentmail/json-ld/agentmail-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentmail-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentmail/vocabulary/agentmail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentmail-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentmail/asyncapi/agentmail-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agentmail-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agentmail/errors/agentmail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentmail-problem-types.yml
- group: other
  href: https://artifacts.apis.io/agentmail/hosts/agentmail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentmail-hosts.yml
- group: build
  href: https://artifacts.apis.io/agentmail/integrations/agentmail-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agentmail-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agentmail/vendors/agentmail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentmail-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentmail.to/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.agentmail.to/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentmail.to/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.agentmail.to/press
- group: operate
  href: https://artifacts.apis.io/agentmail/rate-limits/agentmail-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentmail-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentmail/plans/agentmail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentmail-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentmail.to/
- group: other
  href: https://artifacts.apis.io/agentmail/capabilities/agentmail-capability-edges.yml
  title: AgentMail Business Capability Map
  type: CapabilityMap
  url: capabilities/agentmail-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.agentmail.to
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentmail.to
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentmail.to/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentmail.to/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.agentmail.to/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agentmail.to/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.agentmail.to
- group: operate
  title: ''
  type: Support
  url: https://docs.agentmail.to/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentmail-to
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.agentmail.to/changelog
- group: docs
  href: https://artifacts.apis.io/agentmail/asyncapi/agentmail-websockets-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/agentmail-websockets-asyncapi.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.agentmail.to/webhooks-overview
- group: other
  href: https://artifacts.apis.io/agentmail/overlays/agentmail-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentmail-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/agentmail/authentication/agentmail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentmail-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agentmail/agentic-access/agentmail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentmail-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agentmail/security/agentmail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentmail-domain-security.yml
- group: build
  href: https://artifacts.apis.io/agentmail/packages/agentmail-packages.yml
  title: ''
  type: Packages
  url: packages/agentmail-packages.yml
- group: build
  href: https://artifacts.apis.io/agentmail/packages/agentmail-packages.yml
  title: ''
  type: SDKs
  url: packages/agentmail-packages.yml
- group: build
  href: https://artifacts.apis.io/agentmail/cli/agentmail-cli.yml
  title: ''
  type: CLI
  url: cli/agentmail-cli.yml
- group: agent
  href: https://artifacts.apis.io/agentmail/mcp/agentmail-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentmail-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentmail/llms/agentmail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentmail-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentmail/well-known/agentmail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentmail-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentmail/well-known/agentmail-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/agentmail-api-catalog.json
- group: design
  href: https://artifacts.apis.io/agentmail/conformance/agentmail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentmail-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.agentmail.to/documentation/resources/security-privacy/soc-2-compliance
- group: auth
  href: https://artifacts.apis.io/agentmail/security/agentmail-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentmail-trust-center.yml
- group: design
  href: https://artifacts.apis.io/agentmail/errors/agentmail-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentmail-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentmail/lifecycle/agentmail-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentmail-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentmail/conventions/agentmail-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentmail-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentmail/conventions/agentmail-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentmail-conventions.yml
- group: operate
  href: https://artifacts.apis.io/agentmail/changelog/agentmail-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentmail-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentmail/data-model/agentmail-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentmail-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agentmail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/agentmail/compliance/agentmail-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agentmail-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/openclaw-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail-cli-fern
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail.md
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agentmail-to/agentmail-claude-skill
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.agentmail.to/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentmail.to/.well-known/agent-skills/index.json
created: '2026-07-17'
description: 'AgentMail is an API-first email platform that gives AI agents their own email inboxes to autonomously send, receive, reply to, and act on email. Unlike traditional transactional email APIs built for one-way notifications, AgentMail is designed for two-way threaded conversations: agents create inboxes on demand, read and semantically search messages, manage threads and drafts for human-in-the-loop review, apply labels and allow/block lists, and react to inbound mail in real time over webhooks or WebSockets. It ships a REST API (OpenAPI 3.1), an AsyncAPI 2.6 WebSocket surface, Python/Node/Go SDKs, a CLI, a hosted MCP server, and IMAP/SMTP bridges, with API-key permissions, idempotency, multi-tenant pods, custom domains, and SOC 2 Type I/II compliance.'
finops:
- has_sources: true
  method: derived
  name: AgentMail Finops
  primary_unit: subscription
  service_category: ''
  slug: agentmail-finops
  template: false
image: https://www.agentmail.to/logo.png
json_schemas:
- name: Account
  property_count: 11
  slug: agentmail-accounts-account
- name: ListAccountsResponse
  property_count: 4
  slug: agentmail-accounts-list-accounts-response
- name: UpdateAccountRequest
  property_count: 1
  slug: agentmail-accounts-update-account-request
- name: AgentAttachHumanRequest
  property_count: 1
  slug: agentmail-agent-agent-attach-human-request
- name: AgentAttachHumanResponse
  property_count: 2
  slug: agentmail-agent-agent-attach-human-response
- name: AgentSignupRequest
  property_count: 4
  slug: agentmail-agent-agent-signup-request
- name: AgentSignupResponse
  property_count: 3
  slug: agentmail-agent-agent-signup-response
- name: AgentVerifyRequest
  property_count: 1
  slug: agentmail-agent-agent-verify-request
- name: AgentVerifyResponse
  property_count: 1
  slug: agentmail-agent-agent-verify-response
- name: AgentArmorFeedback
  property_count: 7
  slug: agentmail-agent-armor-agent-armor-feedback
- name: ApiKey
  property_count: 0
  slug: agentmail-api-keys-api-key
- name: CreateApiKeyRequest
  property_count: 0
  slug: agentmail-api-keys-create-api-key-request
- name: CreateApiKeyResponse
  property_count: 9
  slug: agentmail-api-keys-create-api-key-response
- name: CreateApiKeyResult
  property_count: 0
  slug: agentmail-api-keys-create-api-key-result
- name: ListApiKeysResponse
  property_count: 3
  slug: agentmail-api-keys-list-api-keys-response
- name: UpdateApiKeyRequest
  property_count: 2
  slug: agentmail-api-keys-update-api-key-request
- name: App
  property_count: 10
  slug: agentmail-apps-app
- name: ConnectAccepted
  property_count: 3
  slug: agentmail-apps-connect-accepted
- name: ConnectAppBody
  property_count: 2
  slug: agentmail-apps-connect-app-body
- name: ListAppAccountsResponse
  property_count: 5
  slug: agentmail-apps-list-app-accounts-response
- name: ListAppsResponse
  property_count: 4
  slug: agentmail-apps-list-apps-response
- name: SearchAppsResponse
  property_count: 3
  slug: agentmail-apps-search-apps-response
- name: AttachmentResponse
  property_count: 9
  slug: agentmail-attachments-attachment-response
- name: Identity
  property_count: 6
  slug: agentmail-auth-identity
- name: Attendee
  property_count: 6
  slug: agentmail-calendar-attendee
- name: CalendarEvent
  property_count: 32
  slug: agentmail-calendar-calendar-event
- name: Calendar
  property_count: 6
  slug: agentmail-calendar-calendar
- name: CreateCalendarEventRequest
  property_count: 14
  slug: agentmail-calendar-create-calendar-event-request
- name: ListCalendarEventsResponse
  property_count: 4
  slug: agentmail-calendar-list-calendar-events-response
- name: RecurrenceInput
  property_count: 3
  slug: agentmail-calendar-recurrence-input
- name: CreateDomainRequest
  property_count: 6
  slug: agentmail-domains-create-domain-request
- name: Domain
  property_count: 13
  slug: agentmail-domains-domain
- name: GetSetupLinkResponse
  property_count: 7
  slug: agentmail-domains-get-setup-link-response
- name: ListDomainsResponse
  property_count: 4
  slug: agentmail-domains-list-domains-response
- name: UpdateDomainRequest
  property_count: 4
  slug: agentmail-domains-update-domain-request
- name: CreateDraftRequest
  property_count: 14
  slug: agentmail-drafts-create-draft-request
- name: Draft
  property_count: 20
  slug: agentmail-drafts-draft
- name: ListDraftsResponse
  property_count: 4
  slug: agentmail-drafts-list-drafts-response
- name: UpdateDraftRequest
  property_count: 12
  slug: agentmail-drafts-update-draft-request
- name: CreateFileResponse
  property_count: 15
  slug: agentmail-files-create-file-response
- name: FileExpiresAt
  property_count: 0
  slug: agentmail-files-file-expires-at
- name: FilePath
  property_count: 0
  slug: agentmail-files-file-path
- name: File
  property_count: 14
  slug: agentmail-files-file
- name: FileSha256
  property_count: 0
  slug: agentmail-files-file-sha256
- name: ListFilesResponse
  property_count: 4
  slug: agentmail-files-list-files-response
- name: ListInboxEventsResponse
  property_count: 4
  slug: agentmail-inbox-events-list-inbox-events-response
- name: AuthorizeInboxRequest
  property_count: 2
  slug: agentmail-inboxes-authorize-inbox-request
- name: AuthorizeInboxResponse
  property_count: 2
  slug: agentmail-inboxes-authorize-inbox-response
- name: CreateInboxRequest
  property_count: 6
  slug: agentmail-inboxes-create-inbox-request
- name: Inbox
  property_count: 9
  slug: agentmail-inboxes-inbox
- name: ListInboxesResponse
  property_count: 4
  slug: agentmail-inboxes-list-inboxes-response
- name: SearchInboxesResponse
  property_count: 4
  slug: agentmail-inboxes-search-inboxes-response
- name: UpdateInboxRequest
  property_count: 3
  slug: agentmail-inboxes-update-inbox-request
- name: CreateListEntryRequest
  property_count: 2
  slug: agentmail-lists-create-list-entry-request
- name: ListEntry
  property_count: 8
  slug: agentmail-lists-list-entry
- name: ListListEntriesResponse
  property_count: 4
  slug: agentmail-lists-list-list-entries-response
- name: PodListEntry
  property_count: 10
  slug: agentmail-lists-pod-list-entry
- name: PodListListEntriesResponse
  property_count: 4
  slug: agentmail-lists-pod-list-list-entries-response
- name: Message
  property_count: 26
  slug: agentmail-messages-message
- name: RawMessageResponse
  property_count: 4
  slug: agentmail-messages-raw-message-response
- name: ReplyToMessageRequest
  property_count: 11
  slug: agentmail-messages-reply-to-message-request
- name: SendMessageRequest
  property_count: 11
  slug: agentmail-messages-send-message-request
- name: UpdateMessageRequest
  property_count: 2
  slug: agentmail-messages-update-message-request
- name: QueryMetricsResponse
  property_count: 0
  slug: agentmail-metrics-query-metrics-response
- name: QueryRatesResponse
  property_count: 0
  slug: agentmail-metrics-query-rates-response
- name: QueryUsageResponse
  property_count: 0
  slug: agentmail-metrics-query-usage-response
- name: OrganizationLabs
  property_count: 3
  slug: agentmail-organizations-organization-labs
- name: Organization
  property_count: 14
  slug: agentmail-organizations-organization
- name: CreatePodRequest
  property_count: 2
  slug: agentmail-pods-create-pod-request
- name: ListPodsResponse
  property_count: 4
  slug: agentmail-pods-list-pods-response
- name: Pod
  property_count: 5
  slug: agentmail-pods-pod
- name: ListThreadsResponse
  property_count: 4
  slug: agentmail-threads-list-threads-response
- name: SearchThreadsResponse
  property_count: 4
  slug: agentmail-threads-search-threads-response
- name: Thread
  property_count: 20
  slug: agentmail-threads-thread
- name: UpdateThreadRequest
  property_count: 2
  slug: agentmail-threads-update-thread-request
- name: UpdateThreadResponse
  property_count: 2
  slug: agentmail-threads-update-thread-response
- name: CreateInboxWebhookRequest
  property_count: 4
  slug: agentmail-webhooks-create-inbox-webhook-request
- name: CreatePodWebhookRequest
  property_count: 5
  slug: agentmail-webhooks-create-pod-webhook-request
- name: CreateWebhookRequest
  property_count: 6
  slug: agentmail-webhooks-create-webhook-request
- name: ListWebhooksResponse
  property_count: 4
  slug: agentmail-webhooks-list-webhooks-response
- name: CreateInboxPollingWebhookRequest
  property_count: 2
  slug: agentmail-webhooks-polling-create-inbox-polling-webhook-request
- name: CreatePodPollingWebhookRequest
  property_count: 3
  slug: agentmail-webhooks-polling-create-pod-polling-webhook-request
- name: CreatePollingWebhookRequest
  property_count: 4
  slug: agentmail-webhooks-polling-create-polling-webhook-request
- name: CreatePollingWebhookResponse
  property_count: 10
  slug: agentmail-webhooks-polling-create-polling-webhook-response
- name: ListPollingWebhooksResponse
  property_count: 4
  slug: agentmail-webhooks-polling-list-polling-webhooks-response
- name: PollingWebhook
  property_count: 9
  slug: agentmail-webhooks-polling-polling-webhook
- name: UpdateInboxWebhookRequest
  property_count: 2
  slug: agentmail-webhooks-update-inbox-webhook-request
- name: UpdatePodWebhookRequest
  property_count: 4
  slug: agentmail-webhooks-update-pod-webhook-request
- name: UpdateWebhookHeadersRequest
  property_count: 2
  slug: agentmail-webhooks-update-webhook-headers-request
- name: UpdateWebhookRequest
  property_count: 6
  slug: agentmail-webhooks-update-webhook-request
- name: WebhookHeaderNamesResponse
  property_count: 1
  slug: agentmail-webhooks-webhook-header-names-response
- name: Webhook
  property_count: 12
  slug: agentmail-webhooks-webhook
jsonld:
- class_count: 120
  name: Agentmail Context
  property_count: 244
  slug: agentmail-context
layout: provider
mcp_servers:
- description: 'Email inboxes for AI agents: send, receive, reply, search, and manage threaded email over MCP.'
  name: AgentMail
  slug: agentmail
modified: '2026-07-17'
name: AgentMail
nav: Providers
network: true
overview: 'AgentMail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Agent API, API Keys API, Auth API, and 35 more. Tagged areas include Company, Artificial Intelligence, Email, AI Agents, and Inbox.


  The AgentMail catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AgentMail''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 53 more developer resources.'
plans:
- name: AgentMail Plans Pricing
  plan_count: 4
  slug: agentmail-plans-pricing
- name: AgentMail Price Estimates
  plan_count: 0
  slug: agentmail-price-estimates
random_paper: 26
rate_limits:
- limit_count: 3
  name: AgentMail Rate Limits
  slug: agentmail-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AgentMail API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 14
  slug: agentmail-rules
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.87
  coverage:
    artifact_dirs: 43
    catalog_earned: 91.8
    catalog_earned_first_party: 24.0
    catalog_gap: 23.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 28.0
    contract_quality: 82.3
    developer_ergonomics: 79.1
    discoverability: 76.7
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.4
      total: 38
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentmail/agentmail-2026-07-25T195240.png
security:
- kind: authentication
  name: AgentMail Authentication
  slug: agentmail-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AgentMail Domain Security
  slug: agentmail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AgentMail Trust Center
  slug: agentmail-trust-center
  summary_line: SOC 2 Type I (2025-07), SOC 2 Type II (2026-Q1)
skill_count: 3
skills:
- name: human-in-the-loop-draft-review
  slug: agentmail-human-in-the-loop-draft
  url: https://artifacts.apis.io/agentmail/skills/agentmail-human-in-the-loop-draft.md
- name: agentmail
  slug: agentmail-official-skill
  url: https://artifacts.apis.io/agentmail/skills/agentmail-official-skill.md
- name: send-an-email-and-handle-the-reply
  slug: agentmail-send-and-reply
  url: https://artifacts.apis.io/agentmail/skills/agentmail-send-and-reply.md
slug: agentmail
tags:
- Company
- Artificial Intelligence
- Email
- AI Agents
- Inbox
- Messaging
- Webhook
- WebSocket
- SMTP
- IMAP
- MCP
- Developer Tools
- Real-Time
website: https://www.agentmail.to/
---
