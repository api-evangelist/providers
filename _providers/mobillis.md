---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing REST API for distributing prepaid vehicle access. Documented resources include wallet creation and management, PSP-orchestrated top-ups, ledger / transaction history, and webhook regist
  name: Mobillis Open API
  slug: mobillis-open-api
artifact_total: 3
asyncapis:
- description: ''
  name: Mobillis Webhooks
  slug: mobillis-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://mobillis.com/blog/
- group: auth
  href: https://artifacts.apis.io/mobillis/security/mobillis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobillis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobillis.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auth.mobillis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth.mobillis.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://auth.mobillis.com/
- group: agent
  href: https://artifacts.apis.io/mobillis/mcp/mobillis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mobillis-mcp.yml
- group: design
  href: https://artifacts.apis.io/mobillis/asyncapi/mobillis-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mobillis-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mobillis/conventions/mobillis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mobillis-conventions.yml
- group: design
  href: https://artifacts.apis.io/mobillis/lifecycle/mobillis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mobillis-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mobillis/llms/mobillis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobillis-llms.txt
created: '2026-07-17'
description: Mobillis, operated by Reflex Mobility, Inc., is a fintech mobility platform that turns vehicle fleet inventory into a prepaid billing and access product. It sits as an overlay on top of legacy rental and fleet systems rather than replacing them, letting fleet operators collect payment upfront and reach new "everyday driver" segments, while non-fleet distribution partners resell vehicle access through referral links, a white-label front end, or the Mobillis Open APIs. The documented API surface covers wallet creation and management, PSP-orchestrated top-ups, ledger and transaction-history access, and webhook events for low-balance alerts and billing triggers. Mobillis operates from Johannesburg and New York.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mobillis.png
layout: provider
modified: '2026-10-06'
name: Mobillis
nav: Providers
network: true
overview: 'Mobillis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Mobility, Payments, and Wallets.


  The Mobillis catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mobillis'' developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobillis/mobillis-2026-08-07T183851.png
security:
- kind: domain-security
  name: Mobillis Domain Security
  slug: mobillis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mobillis
tags:
- Company
- Fintech
- Mobility
- Payments
- Wallets
- Fleet Management
- Prepaid
- Webhook
- Ledger
website: https://mobillis.com/
---
