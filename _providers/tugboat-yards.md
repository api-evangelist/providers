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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publisher-scoped REST API for the Tugboat audience-funding platform, covering API-key verification, pages, offers and offer issues, subscribers, orders, the deprecated WePay checkouts interface, per-k
  name: Tugboat Yards API (defunct)
  slug: tugboat-yards-api-defunct
artifact_total: 4
asyncapis:
- description: ''
  name: Tugboat Yards Webhooks
  slug: tugboat-yards-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/tugboat-yards/security/tugboat-yards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tugboat-yards-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tugboat-yards/llms/tugboat-yards-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/tugboat-yards-llms.txt
- group: build
  href: https://artifacts.apis.io/tugboat-yards/packages/tugboat-yards-packages.yml
  title: Packages - pytugboat Python client (defunct)
  type: Packages
  url: packages/tugboat-yards-packages.yml
- group: design
  href: https://artifacts.apis.io/tugboat-yards/lifecycle/tugboat-yards-lifecycle.yml
  title: Lifecycle (defunct-company record)
  type: Lifecycle
  url: lifecycle/tugboat-yards-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tugboat-yards/security/tugboat-yards-domain-security.yml
  title: Domain Security probe
  type: DomainSecurity
  url: security/tugboat-yards-domain-security.yml
created: '2026-07-17'
description: Tugboat Yards Inc. was a San Francisco startup (product name "Tugboat") that built tools for independent publishers and media creators to raise direct financial support from their audiences, and was backed by a16z. The company is defunct - the product was live circa 2012-2014, the tugboatyards.com domain was reduced to a registrar parking page by 2016, and as of July 2026 the domain publishes no A/AAAA records. It did operate a real, documented publisher API at api.tugboatyards.com (key-check, pages, offers, subscribers, orders, checkout configuration, placements, and Instant Payment Notification webhooks) with a first-party Python client, pytugboat. That surface is offline; the artifacts in this repository are a historical record recovered from the provider's own 2015 documentation via the Wayback Machine and from the still-live pytugboat docs on Read the Docs. This profile is preserved as part of the a16z venture-portfolio graph in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tugboat-yards.png
layout: provider
modified: '2026-07-21'
name: Tugboat Yards
nav: Providers
network: true
overview: 'Tugboat Yards is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Crowdfunding, and Audience Funding.


  The Tugboat Yards catalog on APIs.io includes 1 event-driven AsyncAPI specification.'
random_paper: 30
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tugboat-yards/tugboat-yards-2026-10-11T131238.png
security:
- kind: authentication
  name: Tugboat Yards Authentication
  slug: tugboat-yards-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tugboat Yards Domain Security
  slug: tugboat-yards-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tugboat-yards
tags:
- Company
- Media
- Publishing
- Crowdfunding
- Audience Funding
- Payments
- Defunct
---
