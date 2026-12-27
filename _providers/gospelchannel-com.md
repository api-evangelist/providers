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
    agent_card: flavored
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
    markdown_negotiation: true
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to church directory data as described in the Guides documentation.
  name: GospelChannel API
  slug: gospelchannel-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gospelchannel-com/llms/gospelchannel-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gospelchannel-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gospelchannel-com/a2a/gospelchannel-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gospelchannel-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/gospelchannel-com/hosts/gospelchannel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gospelchannel-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gospelchannel-com/vendors/gospelchannel-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gospelchannel-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gospelchannel.com/terms
- group: auth
  href: https://artifacts.apis.io/gospelchannel-com/security/gospelchannel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gospelchannel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gospelchannel.com/
- group: company
  title: ''
  type: About
  url: https://gospelchannel.com/about
- group: operate
  title: ''
  type: Contact
  url: https://gospelchannel.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gospelchannel.com/privacy
- group: docs
  title: ''
  type: Guides
  url: https://gospelchannel.com/guides
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://gospelchannel.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GospelChannel is the global church guide for comparing worship style, tradition, location, language, and service times across 81,700+ churches in 109 countries. It helps users find the right church before a first visit by providing detailed information on worship style, community life, and service schedules.
image: https://gospelchannel.com/hero-worship.jpg
layout: provider
modified: '2026-11-10'
name: GospelChannel
nav: Providers
network: true
overview: GospelChannel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Church, Directory, Community, Worship, and Global.
random_paper: 23
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gospelchannel-com/gospelchannel-com-2026-12-08T212947.png
security:
- kind: domain-security
  name: GospelChannel Domain Security
  slug: gospelchannel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gospelchannel-com
tags:
- Church
- Directory
- Community
- Worship
- Global
website: https://gospelchannel.com/
---
