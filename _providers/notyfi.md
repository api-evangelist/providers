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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 3
  name: Notyfi Agentic Access
  operation_count: 26
  slug: notyfi-agentic-access
  summary_line: 26 operations · 18 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.notyfi.com/api/v1
  baseurl_source: declared
  description: The account API from Notyfi — 3 operation(s) for account.
  name: Notyfi Account API
  slug: notyfi-account-api
- baseURL: https://api.notyfi.com/api/v1
  baseurl_source: declared
  description: The billing API from Notyfi — 3 operation(s) for billing.
  name: Notyfi Billing API
  slug: notyfi-billing-api
- baseURL: https://api.notyfi.com/api/v1
  baseurl_source: declared
  description: The keys API from Notyfi — 2 operation(s) for keys.
  name: Notyfi Keys API
  slug: notyfi-keys-api
- baseURL: https://api.notyfi.com/api/v1
  baseurl_source: declared
  description: The trackers API from Notyfi — 6 operation(s) for trackers.
  name: Notyfi Trackers API
  slug: notyfi-trackers-api
- baseURL: https://api.notyfi.com/api/v1
  baseurl_source: declared
  description: The webhooks API from Notyfi — 4 operation(s) for webhooks.
  name: Notyfi Webhooks API
  slug: notyfi-webhooks-api
artifact_total: 18
asyncapis:
- description: ''
  name: Notyfi Webhooks
  slug: notyfi-webhooks
collections:
- collection_type: open
  name: Notyfi account API
  slug: open-notyfi-account-api
- collection_type: open
  name: Notyfi account billing API
  slug: open-notyfi-billing-api
- collection_type: open
  name: Notyfi account keys API
  slug: open-notyfi-keys-api
- collection_type: open
  name: Notyfi account trackers API
  slug: open-notyfi-trackers-api
- collection_type: open
  name: Notyfi account webhooks API
  slug: open-notyfi-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://perceptronml.com/blog/
- group: other
  href: https://artifacts.apis.io/notyfi/capabilities/notyfi-capability-edges.yml
  title: Notyfi Business Capability Map
  type: CapabilityMap
  url: capabilities/notyfi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://notyfi.com
- group: other
  href: https://artifacts.apis.io/notyfi/overlays/notyfi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/notyfi-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://notyfi.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://notyfi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://notyfi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://notyfi.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://notyfi.com/dashboard/#signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notyfi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notyfi.com/privacy
- group: agent
  href: https://artifacts.apis.io/notyfi/mcp/notyfi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notyfi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/notyfi/authentication/notyfi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notyfi-authentication.yml
- group: design
  href: https://artifacts.apis.io/notyfi/conventions/notyfi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notyfi-conventions.yml
- group: design
  href: https://artifacts.apis.io/notyfi/conventions/notyfi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/notyfi-conventions.yml
- group: design
  href: https://artifacts.apis.io/notyfi/errors/notyfi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/notyfi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/notyfi/lifecycle/notyfi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notyfi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/notyfi/asyncapi/notyfi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/notyfi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/notyfi/conformance/notyfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notyfi-conformance.yml
- group: design
  href: https://artifacts.apis.io/notyfi/data-model/notyfi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notyfi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/notyfi/llms/notyfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notyfi-llms.txt
- group: agent
  href: https://artifacts.apis.io/notyfi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/notyfi/agentic-access/notyfi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/notyfi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/notyfi/security/notyfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notyfi-domain-security.yml
created: '2026-07-17'
description: 'Notyfi is a natural-language monitoring and notification service built by Perceptron ML (Y Combinator). Describe what to watch in one sentence -- new lawsuits, layoffs, price drops, listings, RFPs, breaking news -- and Notyfi watches the news, filings, databases, and the open web for it, delivering deduplicated canonical events instantly, hourly, daily, or weekly by email, on a live dashboard, or into agents and workflows via a REST API and a hosted MCP server. The API exposes persistent trackers, their event feeds, HMAC-signed outgoing webhooks, API-key management, account, and Stripe-backed billing. Authenticate with a Notyfi API key (Authorization: Bearer notyfi_mk_... or X-Api-Key).'
image: https://notyfi.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.notyfi.com over HTTP; 6 tools listed.
  name: Notyfi
  slug: notyfi
modified: '2026-10-06'
name: Notyfi
nav: Providers
network: true
overview: 'Notyfi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Billing API, Keys API, and 2 more. Tagged areas include Company, Notification, Monitoring, Webhook, and Real-Time.


  The Notyfi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Notyfi''s developer surface includes engineering blog, documentation, API reference, pricing, signup flow, authentication, and 18 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Notyfi API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: notyfi-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 58.2
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/notyfi/notyfi-2026-08-07T185550.png
security:
- kind: authentication
  name: Notyfi Authentication
  slug: notyfi-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Notyfi Domain Security
  slug: notyfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create a Notyfi tracker and read its events
  slug: notyfi-create-tracker-and-read-events
  url: https://artifacts.apis.io/notyfi/skills/notyfi-create-tracker-and-read-events.md
- name: Subscribe to Notyfi tracker events over webhooks
  slug: notyfi-subscribe-webhooks
  url: https://artifacts.apis.io/notyfi/skills/notyfi-subscribe-webhooks.md
slug: notyfi
tags:
- Company
- Notification
- Monitoring
- Webhook
- Real-Time
- Agents
- MCP
- Alerts
website: https://notyfi.com
---
