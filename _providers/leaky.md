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
  band: human-only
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://leaky.com
- group: auth
  href: https://artifacts.apis.io/leaky/security/leaky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaky-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leaky/llms/leaky-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaky-llms.txt
created: '2026-07-17'
description: Leaky was a US auto-insurance comparison service that operated from 2011 until 31 August 2013. It let consumers compare prices and plans across the nation's top insurers, model "what if" coverage scenarios, and keep all of their policy information in one place with alerts when they could save money. The comparison engine was built by reverse-engineering the pricing models of more than 100 insurers from publicly-available government filings rather than by selling user information to carriers. Leaky reported providing over $300 million of auto-insurance quotes and saving its users more than $40 million before it wound down the consumer business; its commercial-insurance business was acquired by Navion Insurance. The company was backed by 500 Global (500 Startups). Leaky is defunct — leaky.com now serves only a static shutdown notice, all user data was deleted at closure, and there is no developer portal, public API, SDK, or discovery surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leaky.png
layout: provider
modified: '2026-07-19'
name: Leaky
nav: Providers
network: true
overview: Leaky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Auto Insurance, and Insurance Comparison.
random_paper: 14
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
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
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaky/leaky-2026-07-25T224729.png
security:
- kind: domain-security
  name: Leaky Domain Security
  slug: leaky-domain-security
  summary_line: TLSv1.3
slug: leaky
tags:
- Company
- Insurance
- Insurtech
- Auto Insurance
- Insurance Comparison
- Price Comparison
- Consumer Finance
- Defunct
website: https://leaky.com
---
