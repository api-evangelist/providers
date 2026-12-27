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
api_count: 1
apis:
- description: API for Brut's business solutions, advertising and audience insights
  name: Brut Business API
  slug: brut-business-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/brut/hosts/brut-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brut-hosts.yml
- group: other
  href: https://artifacts.apis.io/brut/vendors/brut-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brut-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.brut.media/hc/fr
- group: auth
  href: https://artifacts.apis.io/brut/security/brut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brands.brut.media/en/home
- group: company
  title: ''
  type: Blog
  url: https://brands.brut.media/blog
- group: docs
  title: ''
  type: Documentation
  url: https://brands.brut.media/en/brut-for-business
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brut.media/fr/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brut.media/fr/privacy
coverage:
  checked: '2026-10-06'
  detail: Documentation pages are HTML with no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://brands.brut.media/en/brut-for-business
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Brut is Europe’s leading social media outlet, delivering news and cultural content to young audiences across four continents. Launched in 2016, Brut operates a multi‑platform network including video, articles, and social channels, reaching millions daily. It offers branded content, advertising solutions, and audience insights for businesses.
layout: provider
modified: '2026-10-06'
name: Brut
nav: Providers
network: true
overview: 'Brut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, News, Social, and Video.


  Brut''s developer surface includes support, engineering blog, documentation, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brut/brut-2026-11-03T122710.png
security:
- kind: domain-security
  name: Brut Domain Security
  slug: brut-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brut
tags:
- Company
- Media
- News
- Social
- Video
- Advertising
website: https://brands.brut.media/en/home
---
