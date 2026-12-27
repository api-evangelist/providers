---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Oneflow Agentic Access
  operation_count: 28
  slug: oneflow-agentic-access
  summary_line: 28 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Inline collaboration comments on a contract.
  name: Oneflow Comments API
  phrasing_intents:
  - id: getContractComments
    intent: List comments on a contract
    question: What inline comments have been left on a contract during negotiation?
  phrasing_ops: 1
  slug: oneflow-comments-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Download the files (PDF / signed documents) attached to a contract.
  name: Oneflow Contract Files API
  phrasing_intents:
  - id: getContractFile
    intent: Download a contract file
    question: How do I download the signed PDF of a contract?
  phrasing_ops: 1
  slug: oneflow-contract-files-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Create, retrieve, update, publish, copy, and delete contracts.
  name: Oneflow Contracts API
  phrasing_intents:
  - id: listContracts
    intent: List contracts
    question: Which contracts are available to me?
  - id: createContract
    intent: Create a contract from a template
    question: How do I create a contract from a template?
  - id: getContract
    intent: Get a contract
    question: What are the details of a contract?
  - id: updateContract
    intent: Update a draft contract
    question: Can I update the top-level info of a draft contract?
  - id: deleteContract
    intent: Delete a contract
    question: Can I delete a contract I no longer need?
  - id: publishContract
    intent: Publish a draft contract
    question: How do I send a draft contract out for signature?
  - id: copyContract
    intent: Copy a contract
    question: Can I duplicate an existing contract?
  phrasing_ops: 7
  slug: oneflow-contracts-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Custom / merge fields on contracts and template types.
  name: Oneflow Data Fields API
  phrasing_intents:
  - id: getTemplateTypeDataFields
    intent: List the data fields on a template type
    question: Which data fields are defined on a template type?
  - id: getContractDataFields
    intent: List the data fields on a contract
    question: Which data fields are filled in on a contract?
  - id: updateContractDataFields
    intent: Update a draft contract's data fields
    question: How do I change the values of fields on a draft contract?
  phrasing_ops: 3
  slug: oneflow-data-fields-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Signatories and viewers belonging to a party.
  name: Oneflow Participants API
  phrasing_intents:
  - id: createParticipant
    intent: Add a signatory or viewer to a party
    question: How do I add a signatory to a party on a draft contract?
  - id: updateParticipant
    intent: Update a participant on a party
    question: Can I change a participant's email on a draft contract?
  - id: deleteParticipant
    intent: Remove a participant from a party
    question: How do I remove a signatory from a party on a draft contract?
  phrasing_ops: 3
  slug: oneflow-participants-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Counterparty companies or individuals on a contract.
  name: Oneflow Parties API
  phrasing_intents:
  - id: createParty
    intent: Add a counterparty to a contract
    question: How do I add a company or individual as a counterparty to a draft contract?
  - id: updateParty
    intent: Update a party on a contract
    question: Can I change a party's name or country on a draft contract?
  - id: deleteParty
    intent: Remove a party from a contract
    question: How do I remove a counterparty from a draft contract?
  phrasing_ops: 3
  slug: oneflow-parties-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Health check and token validation.
  name: Oneflow Ping API
  phrasing_intents:
  - id: ping
    intent: Check API connectivity and token
    question: Is the Oneflow API up and reachable?
  phrasing_ops: 1
  slug: oneflow-ping-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Templates and template types used to create contracts.
  name: Oneflow Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List available templates
    question: Which contract templates can I use?
  - id: getTemplateTypes
    intent: List template types
    question: What template types are defined in my account?
  phrasing_ops: 2
  slug: oneflow-templates-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Users in an account.
  name: Oneflow Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the account
    question: Who are the users in my Oneflow account?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user by their ID?
  phrasing_ops: 2
  slug: oneflow-users-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Subscriptions delivering contract lifecycle events to a callback URL.
  name: Oneflow Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are configured in my account?
  - id: createWebhook
    intent: Subscribe a URL to contract events
    question: How do I get contract lifecycle events delivered to my own server?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What URL and event types does a specific webhook use?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending events to my server?
  phrasing_ops: 4
  slug: oneflow-webhooks-api
- baseURL: https://api.oneflow.com/v1
  baseurl_source: declared
  description: Organizational containers that scope templates and contracts.
  name: Oneflow Workspaces API
  phrasing_intents:
  - id: getWorkspaces
    intent: List workspaces in my account
    question: Which workspaces exist in my Oneflow account?
  phrasing_ops: 1
  slug: oneflow-workspaces-api
artifact_total: 31
collections:
- collection_type: open
  name: Oneflow Public Comments API
  slug: open-oneflow-comments-api
- collection_type: open
  name: Oneflow Public Comments Contract Files API
  slug: open-oneflow-contract-files-api
- collection_type: open
  name: Oneflow Public Comments Contracts API
  slug: open-oneflow-contracts-api
- collection_type: open
  name: Oneflow Public Comments Data Fields API
  slug: open-oneflow-data-fields-api
- collection_type: open
  name: Oneflow Public Comments Participants API
  slug: open-oneflow-participants-api
- collection_type: open
  name: Oneflow Public Comments Parties API
  slug: open-oneflow-parties-api
- collection_type: open
  name: Oneflow Public Comments Ping API
  slug: open-oneflow-ping-api
- collection_type: open
  name: Oneflow Public Comments Templates API
  slug: open-oneflow-templates-api
- collection_type: open
  name: Oneflow Public Comments Users API
  slug: open-oneflow-users-api
- collection_type: open
  name: Oneflow Public Comments Webhooks API
  slug: open-oneflow-webhooks-api
- collection_type: open
  name: Oneflow Public Comments Workspaces API
  slug: open-oneflow-workspaces-api
- collection_type: open
  name: Oneflow Public API
  slug: open-oneflow
common:
- group: company
  title: ''
  type: Blog
  url: https://oneflow.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://oneflow.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/oneflow/capabilities/oneflow-capability-edges.yml
  title: Oneflow Business Capability Map
  type: CapabilityMap
  url: capabilities/oneflow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oneflow/agentic-access/oneflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oneflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oneflow/security/oneflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oneflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oneflow/security/oneflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oneflow/authentication/oneflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oneflow-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oneflowcom
- group: company
  title: ''
  type: Website
  url: https://oneflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.oneflow.com
- group: commercial
  href: https://artifacts.apis.io/oneflow/plans/oneflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oneflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oneflow/rate-limits/oneflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oneflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oneflow/finops/oneflow-finops.yml
  title: ''
  type: FinOps
  url: finops/oneflow-finops.yml
created: '2026-07-03'
description: Oneflow is a contract lifecycle management and e-signature platform that turns static documents into smart, data-rich digital contracts - covering creation from templates, negotiation, e-signing, and post-sign lifecycle management. The Oneflow Public API is a REST API at https://api.oneflow.com/v1 authenticated with an account API token (x-oneflow-api-token) plus an acting-user email header (x-oneflow-user-email) for permission checks. It lets teams programmatically create contracts from templates, add parties and participants, fill data fields and products, publish contracts for signing, download signed files, and subscribe to contract lifecycle events via webhooks. API access and webhooks are available on the Business and Enterprise plans.
finops:
- has_sources: true
  method: generated
  name: Oneflow Finops
  primary_unit: ''
  service_category: Contract Lifecycle Management and E-Signature
  slug: oneflow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oneflow.png
layout: provider
modified: '2026-10-06'
name: Oneflow
nav: Providers
network: true
overview: 'Oneflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Comments API, Contract Files API, Contracts API, and 8 more. Tagged areas include Contract Management, Contract Lifecycle Management, E-Signature, Digital Contracts, and Document Automation.


  The Oneflow catalog on APIs.io includes 1 Spectral governance ruleset.


  Oneflow''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Oneflow Plans Pricing
  plan_count: 4
  slug: oneflow-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Oneflow Rate Limits
  slug: oneflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Oneflow API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 6
  slug: oneflow-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oneflow/oneflow-2026-08-07T190311.png
security:
- kind: authentication
  name: Oneflow Authentication
  slug: oneflow-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Oneflow Domain Security
  slug: oneflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oneflow Vulnerability Disclosure
  slug: oneflow-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oneflow
tags:
- Contract Management
- Contract Lifecycle Management
- E-Signature
- Digital Contracts
- Document Automation
website: https://oneflow.com
---
