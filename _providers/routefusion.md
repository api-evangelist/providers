---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Routefusion Agentic Access
  operation_count: 53
  slug: routefusion-agentic-access
  summary_line: 53 operations · 49 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (00 Disregard) API from Routefusion — 1 operation(s) for graphql (00 disregard).
  name: Routefusion Graphql (00 Disregard) API
  phrasing_intents:
  - id: create-wallet-transfer
    intent: Create a wallet for an entity
    question: How do I create a wallet for a single entity?
  phrasing_ops: 1
  slug: routefusion-graphql-00-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (001 Disregard) API from Routefusion — 1 operation(s) for graphql (001 disregard).
  name: Routefusion Graphql (001 Disregard) API
  phrasing_intents:
  - id: finalize-wallet-transfer
    intent: Finalize a wallet transfer
    question: How do I finalize a transfer into a wallet?
  phrasing_ops: 1
  slug: routefusion-graphql-001-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (016 Disregard) 1 API from Routefusion — 1 operation(s) for graphql (016 disregard) 1.
  name: Routefusion Graphql (016 Disregard) 1 API
  phrasing_intents:
  - id: resource-corridors-1
    intent: List corridors, countries and currencies for beneficiaries
    question: Which countries and currencies can I create beneficiaries in?
  phrasing_ops: 1
  slug: routefusion-graphql-016-disregard-1-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (10 Disregard) API from Routefusion — 1 operation(s) for graphql (10 disregard).
  name: Routefusion Graphql (10 Disregard) API
  phrasing_intents:
  - id: create-representative
    intent: Create a business representative
    question: How do I add a person as a representative of a business entity?
  phrasing_ops: 1
  slug: routefusion-graphql-10-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (11 Disregard) API from Routefusion — 1 operation(s) for graphql (11 disregard).
  name: Routefusion Graphql (11 Disregard) API
  phrasing_intents:
  - id: update-representative
    intent: Update a business representative
    question: How do I change the contact person on a business entity?
  phrasing_ops: 1
  slug: routefusion-graphql-11-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (12 Disregard) API from Routefusion — 1 operation(s) for graphql (12 disregard).
  name: Routefusion Graphql (12 Disregard) API
  phrasing_intents:
  - id: create-personal-entity
    intent: Create a personal entity
    question: How do I create a personal entity for a customer?
  phrasing_ops: 1
  slug: routefusion-graphql-12-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (13 Disregard) API from Routefusion — 1 operation(s) for graphql (13 disregard).
  name: Routefusion Graphql (13 Disregard) API
  phrasing_intents:
  - id: create-business-entity
    intent: Create a business entity
    question: How do I set up a business entity so I can create beneficiaries and transfers?
  phrasing_ops: 1
  slug: routefusion-graphql-13-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (14 Disregard) API from Routefusion — 1 operation(s) for graphql (14 disregard).
  name: Routefusion Graphql (14 Disregard) API
  phrasing_intents:
  - id: update-business-entity
    intent: Update a business entity
    question: How do I change the details of a business entity?
  phrasing_ops: 1
  slug: routefusion-graphql-14-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (15 Disregard) API from Routefusion — 1 operation(s) for graphql (15 disregard).
  name: Routefusion Graphql (15 Disregard) API
  phrasing_intents:
  - id: finalize-entity
    intent: Finalize an entity for onboarding
    question: How do I mark an entity as ready for onboarding?
  phrasing_ops: 1
  slug: routefusion-graphql-15-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (16 Disregard) API from Routefusion — 1 operation(s) for graphql (16 disregard).
  name: Routefusion Graphql (16 Disregard) API
  phrasing_intents:
  - id: beneficiary
    intent: Look up a beneficiary
    question: How do I fetch one beneficiary by ID?
  phrasing_ops: 1
  slug: routefusion-graphql-16-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (17 Disregard) API from Routefusion — 1 operation(s) for graphql (17 disregard).
  name: Routefusion Graphql (17 Disregard) API
  phrasing_intents:
  - id: entity-beneficiaries
    intent: Look up a beneficiary
    question: How do I fetch a single beneficiary by ID?
  phrasing_ops: 1
  slug: routefusion-graphql-17-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (19 Disregard) API from Routefusion — 1 operation(s) for graphql (19 disregard).
  name: Routefusion Graphql (19 Disregard) API
  phrasing_intents:
  - id: beneficiaries-page
    intent: List my organization's beneficiaries
    question: Which beneficiaries belong to my organization?
  phrasing_ops: 1
  slug: routefusion-graphql-19-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (20 Disregard) 1 API from Routefusion — 1 operation(s) for graphql (20 disregard) 1.
  name: Routefusion Graphql (20 Disregard) 1 API
  phrasing_intents:
  - id: beneficiary-required-fields-1
    intent: List required beneficiary fields for a corridor
    question: Which fields are required to create a beneficiary on a given corridor?
  phrasing_ops: 1
  slug: routefusion-graphql-20-disregard-1-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (21 Disregard) API from Routefusion — 1 operation(s) for graphql (21 disregard).
  name: Routefusion Graphql (21 Disregard) API
  phrasing_intents:
  - id: create-personal-beneficiary
    intent: Add a personal beneficiary
    question: How do I add someone who can receive payments from my entity?
  phrasing_ops: 1
  slug: routefusion-graphql-21-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (22 Disregard) API from Routefusion — 1 operation(s) for graphql (22 disregard).
  name: Routefusion Graphql (22 Disregard) API
  phrasing_intents:
  - id: create-business-beneficiary
    intent: Create a business beneficiary
    question: How do I set up a company to receive payments?
  phrasing_ops: 1
  slug: routefusion-graphql-22-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (23 Disregard) API from Routefusion — 1 operation(s) for graphql (23 disregard).
  name: Routefusion Graphql (23 Disregard) API
  phrasing_intents:
  - id: update-personal-beneficiary
    intent: Update a personal beneficiary
    question: Can I change the details of a beneficiary I already added?
  phrasing_ops: 1
  slug: routefusion-graphql-23-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (24 Disregard) API from Routefusion — 1 operation(s) for graphql (24 disregard).
  name: Routefusion Graphql (24 Disregard) API
  phrasing_intents:
  - id: update-business-beneficiary
    intent: Update a business beneficiary
    question: How do I change the details on a beneficiary I already created for my business?
  phrasing_ops: 1
  slug: routefusion-graphql-24-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (26 Disregard) API from Routefusion — 1 operation(s) for graphql (26 disregard).
  name: Routefusion Graphql (26 Disregard) API
  phrasing_intents:
  - id: create-webhook-subscription
    intent: Subscribe to webhook events
    question: How do I get RouteFusion to send me webhook events when my routes change?
  phrasing_ops: 1
  slug: routefusion-graphql-26-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (27 Disregard) API from Routefusion — 1 operation(s) for graphql (27 disregard).
  name: Routefusion Graphql (27 Disregard) API
  phrasing_intents:
  - id: disable-webhook-subscription
    intent: Disable a webhook subscription
    question: How do I stop a webhook I configured earlier?
  phrasing_ops: 1
  slug: routefusion-graphql-27-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (29 Disregard) API from Routefusion — 1 operation(s) for graphql (29 disregard).
  name: Routefusion Graphql (29 Disregard) API
  phrasing_intents:
  - id: findbank
    intent: Find a bank by routing info
    question: Which bank has a given SWIFT code or IBAN?
  phrasing_ops: 1
  slug: routefusion-graphql-29-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (3 Disregard) API from Routefusion — 1 operation(s) for graphql (3 disregard).
  name: Routefusion Graphql (3 Disregard) API
  phrasing_intents:
  - id: create-user
    intent: Create a user in the organization
    question: How do I add a new user to my organization as an admin?
  phrasing_ops: 1
  slug: routefusion-graphql-3-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (30 1 Disregard) API from Routefusion — 1 operation(s) for graphql (30 1 disregard).
  name: Routefusion Graphql (30 1 Disregard) API
  phrasing_intents:
  - id: transfer-1
    intent: List Purpose of Payment codes
    question: What purpose codes can I set on a payment?
  phrasing_ops: 1
  slug: routefusion-graphql-30-1-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (30 Disregard) API from Routefusion — 1 operation(s) for graphql (30 disregard).
  name: Routefusion Graphql (30 Disregard) API
  phrasing_intents:
  - id: transfer
    intent: Get a single transfer
    question: How do I look up one transfer by its ID?
  phrasing_ops: 1
  slug: routefusion-graphql-30-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (31 Disregard) API from Routefusion — 1 operation(s) for graphql (31 disregard).
  name: Routefusion Graphql (31 Disregard) API
  phrasing_intents:
  - id: transfer-copy
    intent: List an organization's transfers
    question: What transfers has my organization made?
  phrasing_ops: 1
  slug: routefusion-graphql-31-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (32 Disregard) API from Routefusion — 1 operation(s) for graphql (32 disregard).
  name: Routefusion Graphql (32 Disregard) API
  phrasing_intents:
  - id: get-rate
    intent: Get the current exchange rate for a currency pair
    question: What is the current exchange rate between two currencies?
  phrasing_ops: 1
  slug: routefusion-graphql-32-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (33 Disregard) API from Routefusion — 1 operation(s) for graphql (33 disregard).
  name: Routefusion Graphql (33 Disregard) API
  phrasing_intents:
  - id: get-mid-market-rate
    intent: Get the mid-market exchange rate
    question: What is the current mid-market rate for a currency pair?
  phrasing_ops: 1
  slug: routefusion-graphql-33-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (34 Disregard) API from Routefusion — 1 operation(s) for graphql (34 disregard).
  name: Routefusion Graphql (34 Disregard) API
  phrasing_intents:
  - id: transfer-receipt
    intent: Get a PDF receipt for a transfer
    question: Can I download a PDF receipt for a transfer?
  phrasing_ops: 1
  slug: routefusion-graphql-34-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (35 Disregard) API from Routefusion — 1 operation(s) for graphql (35 disregard).
  name: Routefusion Graphql (35 Disregard) API
  phrasing_intents:
  - id: incoming-transfers-page
    intent: List incoming transfers to my organization
    question: Which incoming transfers have been credited to my organization?
  phrasing_ops: 1
  slug: routefusion-graphql-35-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (37 Disregard) API from Routefusion — 1 operation(s) for graphql (37 disregard).
  name: Routefusion Graphql (37 Disregard) API
  phrasing_intents:
  - id: organization-virtual-accounts-page
    intent: List virtual accounts in my organization
    question: Which virtual accounts belong to my organization?
  phrasing_ops: 1
  slug: routefusion-graphql-37-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (38 Disregard) API from Routefusion — 1 operation(s) for graphql (38 disregard).
  name: Routefusion Graphql (38 Disregard) API
  phrasing_intents:
  - id: create-transfer
    intent: Create a transfer
    question: How do I set up a transfer without sending it yet?
  phrasing_ops: 1
  slug: routefusion-graphql-38-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (4 Disregard) API from Routefusion — 1 operation(s) for graphql (4 disregard).
  name: Routefusion Graphql (4 Disregard) API
  phrasing_intents:
  - id: entity
    intent: Fetch a single entity's data
    question: Can I retrieve one entity by its ID through the GraphQL endpoint?
  phrasing_ops: 1
  slug: routefusion-graphql-4-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (40 Disregard) API from Routefusion — 1 operation(s) for graphql (40 disregard).
  name: Routefusion Graphql (40 Disregard) API
  phrasing_intents:
  - id: update-transfer
    intent: Update a transfer before finalizing
    question: Can I change a transfer's details before it goes through?
  phrasing_ops: 1
  slug: routefusion-graphql-40-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (41 Disregard) (COPY) API from Routefusion — 1 operation(s) for graphql (41 disregard) (copy).
  name: Routefusion Graphql (41 Disregard) (COPY) API
  phrasing_intents:
  - id: get-transfer-quote
    intent: Lock a transfer rate for a set time
    question: Can I lock in a rate for a transfer before I send it?
  phrasing_ops: 1
  slug: routefusion-graphql-41-disregard-copy-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (42 Disregard) API from Routefusion — 1 operation(s) for graphql (42 disregard).
  name: Routefusion Graphql (42 Disregard) API
  phrasing_intents:
  - id: create-virtual-account
    intent: Create a virtual account
    question: How do I create a virtual account for a customer?
  phrasing_ops: 1
  slug: routefusion-graphql-42-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (42disregard) API from Routefusion — 1 operation(s) for graphql (42disregard).
  name: Routefusion Graphql (42disregard) API
  phrasing_intents:
  - id: finalize-transfer
    intent: Finalize a transfer
    question: How do I execute a transfer once it's ready?
  phrasing_ops: 1
  slug: routefusion-graphql-42disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (43 Disregard) API from Routefusion — 1 operation(s) for graphql (43 disregard).
  name: Routefusion Graphql (43 Disregard) API
  phrasing_intents:
  - id: wallet
    intent: Get a single wallet's data
    question: What does a particular wallet contain?
  phrasing_ops: 1
  slug: routefusion-graphql-43-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (44 Disregard) (COPY) API from Routefusion — 1 operation(s) for graphql (44 disregard) (copy).
  name: Routefusion Graphql (44 Disregard) (COPY) API
  phrasing_intents:
  - id: entity-wallets
    intent: Get an entity's wallet data
    question: How do I see the wallet balances and transactions for one entity?
  phrasing_ops: 1
  slug: routefusion-graphql-44-disregard-copy-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (45 Disregard) API from Routefusion — 1 operation(s) for graphql (45 disregard).
  name: Routefusion Graphql (45 Disregard) API
  phrasing_intents:
  - id: organization-entity-wallets
    intent: Get an organization's wallet data
    question: Where can I see all the wallet balances for one organization?
  phrasing_ops: 1
  slug: routefusion-graphql-45-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (46 Disregard) API from Routefusion — 1 operation(s) for graphql (46 disregard).
  name: Routefusion Graphql (46 Disregard) API
  phrasing_intents:
  - id: wallet-funding-instructions
    intent: Get instructions to fund a wallet
    question: How do I send a bank payment into a wallet?
  phrasing_ops: 1
  slug: routefusion-graphql-46-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (47 Disregard) API from Routefusion — 1 operation(s) for graphql (47 disregard).
  name: Routefusion Graphql (47 Disregard) API
  phrasing_intents:
  - id: create-wallet
    intent: Create a wallet for an entity
    question: How do I create a wallet for a single entity?
  phrasing_ops: 1
  slug: routefusion-graphql-47-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (48 Disregard) API from Routefusion — 1 operation(s) for graphql (48 disregard).
  name: Routefusion Graphql (48 Disregard) API
  phrasing_intents:
  - id: sandbox-add-balance-to-wallet
    intent: Add money to a sandbox wallet
    question: How do I top up a wallet in the sandbox?
  phrasing_ops: 1
  slug: routefusion-graphql-48-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (50 Disregard) API from Routefusion — 1 operation(s) for graphql (50 disregard).
  name: Routefusion Graphql (50 Disregard) API
  phrasing_intents:
  - id: delete-representative
    intent: Remove a representative from an entity
    question: How do I take a person off an entity's representative list?
  phrasing_ops: 1
  slug: routefusion-graphql-50-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (51 Disregard) (COPY) API from Routefusion — 1 operation(s) for graphql (51 disregard) (copy).
  name: Routefusion Graphql (51 Disregard) (COPY) API
  phrasing_intents:
  - id: entities-page
    intent: List entities matching a filter
    question: Which entities match a given filter?
  phrasing_ops: 1
  slug: routefusion-graphql-51-disregard-copy-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (6 Disregard) API from Routefusion — 1 operation(s) for graphql (6 disregard).
  name: Routefusion Graphql (6 Disregard) API
  phrasing_intents:
  - id: user-entities
    intent: List entities managed by the user
    question: Which entities are under my management?
  phrasing_ops: 1
  slug: routefusion-graphql-6-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (7 Disregard) API from Routefusion — 1 operation(s) for graphql (7 disregard).
  name: Routefusion Graphql (7 Disregard) API
  phrasing_intents:
  - id: organization-entities
    intent: List all entities in the organization
    question: Which entities are registered under my organization?
  phrasing_ops: 1
  slug: routefusion-graphql-7-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (8 Disregard API from Routefusion — 1 operation(s) for graphql (8 disregard.
  name: Routefusion Graphql (8 Disregard API
  phrasing_intents:
  - id: entity-required-fields
    intent: List required fields for an entity
    question: Which fields are required when creating an entity?
  phrasing_ops: 1
  slug: routefusion-graphql-8-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (80 Disregard) API from Routefusion — 1 operation(s) for graphql (80 disregard).
  name: Routefusion Graphql (80 Disregard) API
  phrasing_intents:
  - id: my-user
    intent: Get the current user
    question: Who am I logged in as?
  phrasing_ops: 1
  slug: routefusion-graphql-80-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql (9 Disregard) API from Routefusion — 1 operation(s) for graphql (9 disregard).
  name: Routefusion Graphql (9 Disregard) API
  phrasing_intents:
  - id: representative-required-fields
    intent: Get the required fields for a representative
    question: Which fields are required when creating a representative?
  phrasing_ops: 1
  slug: routefusion-graphql-9-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graphql COPY API from Routefusion — 1 operation(s) for graphql copy.
  name: Routefusion Graphql COPY API
  phrasing_intents:
  - id: organization-users
    intent: List users in an organization
    question: Who are the users in my organization?
  phrasing_ops: 1
  slug: routefusion-graphql-copy-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Query (8 Disregard) API from Routefusion — 1 operation(s) for query (8 disregard).
  name: Routefusion Query (8 Disregard) API
  phrasing_intents:
  - id: verified-organization-entities
    intent: List verified entities in my organization
    question: Which entities under my organization have been verified?
  phrasing_ops: 1
  slug: routefusion-query-8-disregard-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Routefusion Api API from Routefusion — 1 operation(s) for routefusion api.
  name: Routefusion Routefusion API
  phrasing_intents:
  - id: get_graphql
    intent: Run a GraphQL query
    question: How do I run a GraphQL query against the RouteFusion API?
  phrasing_ops: 1
  slug: routefusion-routefusion-api-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Upload Transfer Document API from Routefusion — 1 operation(s) for upload transfer document.
  name: Routefusion Upload Transfer Document API
  phrasing_intents:
  - id: upload-transfer-document
    intent: Upload a transfer document (deprecated)
    question: Can I still upload a transfer document with the deprecated endpoint?
  phrasing_ops: 1
  slug: routefusion-upload-transfer-document-api
- baseURL: https://external.routefusion.com/graphql
  baseurl_source: declared
  description: The Graph QL API from Routefusion — 1 operation(s) for graph ql.
  name: Routefusion Graph QL API
  phrasing_intents:
  - id: changetransferstate
    intent: Change a transfer's state in sandbox
    question: How do I move a sandbox transfer to a different state to test its webhook?
  phrasing_ops: 1
  slug: routefusion-graph-ql-api
artifact_total: 60
asyncapis:
- description: ''
  name: Routefusion Webhooks
  slug: routefusion-webhooks
common:
- group: other
  href: https://artifacts.apis.io/routefusion/capabilities/routefusion-capability-edges.yml
  title: Routefusion Business Capability Map
  type: CapabilityMap
  url: capabilities/routefusion-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/routefusion/agentic-access/routefusion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/routefusion-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/routefusion/rules/routefusion-rules.yml
  title: ''
  type: Spectral
  url: rules/routefusion-rules.yml
- group: other
  href: https://artifacts.apis.io/routefusion/vendors/routefusion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/routefusion-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://routefusion.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.routefusion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.routefusion.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.routefusion.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.routefusion.com/docs/send-your-first-payment-v2
- group: company
  title: ''
  type: Blog
  url: https://routefusion.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/routefusion
- group: operate
  title: ''
  type: StatusPage
  url: https://status.routefusion.com
- group: operate
  title: ''
  type: Support
  url: https://routefusion.com/contact
- group: start
  title: ''
  type: Login
  url: https://accounts.routefusion.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://routefusion.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routefusion.com/legal/privacy
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/2597780/TzCV3Q8u
- group: build
  href: https://artifacts.apis.io/routefusion/packages/routefusion-packages.yml
  title: ''
  type: SDKs
  url: packages/routefusion-packages.yml
- group: build
  href: https://artifacts.apis.io/routefusion/packages/routefusion-packages.yml
  title: ''
  type: Packages
  url: packages/routefusion-packages.yml
- group: design
  href: https://artifacts.apis.io/routefusion/asyncapi/routefusion-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/routefusion-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/routefusion/authentication/routefusion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/routefusion-authentication.yml
- group: start
  href: https://artifacts.apis.io/routefusion/sandbox/routefusion-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/routefusion-sandbox.yml
- group: design
  href: https://artifacts.apis.io/routefusion/conventions/routefusion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/routefusion-conventions.yml
- group: design
  href: https://artifacts.apis.io/routefusion/errors/routefusion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/routefusion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/routefusion/lifecycle/routefusion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/routefusion-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/routefusion/lifecycle/routefusion-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/routefusion-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/routefusion/data-model/routefusion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/routefusion-data-model.yml
- group: design
  href: https://artifacts.apis.io/routefusion/conformance/routefusion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/routefusion-conformance.yml
- group: agent
  href: https://artifacts.apis.io/routefusion/mcp/routefusion-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/routefusion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/routefusion/llms/routefusion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/routefusion-llms.txt
- group: agent
  href: https://artifacts.apis.io/routefusion/well-known/routefusion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routefusion-well-known.yml
- group: auth
  href: https://artifacts.apis.io/routefusion/security/routefusion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routefusion-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/routefusion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/routefusion/terms/routefusion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/routefusion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/routefusion/privacy/routefusion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/routefusion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/routefusion/eligibility/routefusion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/routefusion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/routefusion/ai-preferences/routefusion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/routefusion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/routefusion/data-license/routefusion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/routefusion-data-license.yml
created: '2026-07-17'
description: Routefusion is a global payments infrastructure platform that lets platforms, fintechs, and marketplaces move money across borders through a single GraphQL API. It supports payouts to 180+ countries over SWIFT, local rails, and stablecoin (USDC), non-resident and FDIC/virtual accounts in multiple currencies, multi-currency wallets, FX rate locking and quotes, beneficiary and entity onboarding with compliance review, incoming-transfer reconciliation, and Ed25519-signed webhooks. The API is GraphQL over HTTPS with bearer-token authentication and a full sandbox environment. This profile was added to the API Evangelist network as a portfolio company of Initialized Capital and enriched from Routefusion's public developer documentation.
image: https://routefusion.com/images/routefusion-logo.png
layout: provider
modified: '2026-07-21'
name: Routefusion
nav: Providers
network: true
overview: 'Routefusion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Graphql (00 Disregard) API, Graphql (001 Disregard) API, Graphql (016 Disregard) 1 API, and 50 more. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Global Payments.


  The Routefusion catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Routefusion''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 31 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Routefusion API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 3
  slug: routefusion-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.81
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 63.0
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 53
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/routefusion/routefusion-2026-08-17T081642.png
security:
- kind: authentication
  name: Routefusion Authentication
  slug: routefusion-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Routefusion Domain Security
  slug: routefusion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Send your first cross-border payment
  slug: routefusion-send-first-payment
  url: https://artifacts.apis.io/routefusion/skills/routefusion-send-first-payment.md
- name: Subscribe to and verify webhooks
  slug: routefusion-webhooks-setup
  url: https://artifacts.apis.io/routefusion/skills/routefusion-webhooks-setup.md
slug: routefusion
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Global Payments
- Foreign Exchange
- Wallets
- GraphQL
- Stablecoins
website: https://routefusion.com/
---
