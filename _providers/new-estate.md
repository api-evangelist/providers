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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing real‑estate listings, agents, and client interactions.
  name: New Estate API
  slug: new-estate-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/new-estate/llms/new-estate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/new-estate-llms.txt
- group: agent
  href: https://artifacts.apis.io/new-estate/well-known/new-estate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/new-estate-well-known.yml
- group: other
  href: https://artifacts.apis.io/new-estate/hosts/new-estate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/new-estate-hosts.yml
- group: other
  href: https://artifacts.apis.io/new-estate/vendors/new-estate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/new-estate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/new-estate/security/new-estate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-estate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://new.estate/
- group: docs
  title: ''
  type: Documentation
  url: https://new.estate/en-US/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://new.estate/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://new.estate/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://new.estate/en-US/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: New Estate is a global property listing portal that enables individuals, agencies, and brokers to post real‑estate listings for free. The platform offers premium features, pricing plans, and extensive documentation for managing listings, agents, and client interactions. It provides tools for importing listings, handling inquiries, and integrating AI assistants to enhance the user experience across multiple languages.
image: https://new.estate/og/en.jpg
layout: provider
modified: '2026-11-19'
name: New Estate
nav: Providers
network: true
overview: 'New Estate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Listings, Platform, and Property.


  New Estate''s developer surface includes documentation and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New Estate Domain Security
  slug: new-estate-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: new-estate
tags:
- Real Estate
- Listings
- Platform
- Property
website: https://new.estate/
---
