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
- group: other
  href: https://artifacts.apis.io/anghami/hosts/anghami-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anghami-hosts.yml
- group: other
  href: https://artifacts.apis.io/anghami/vendors/anghami-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anghami-vendors.yml
- group: build
  href: https://artifacts.apis.io/anghami/packages/anghami-packages.yml
  title: ''
  type: SDKs
  url: packages/anghami-packages.yml
- group: build
  href: https://artifacts.apis.io/anghami/packages/anghami-packages.yml
  title: ''
  type: Packages
  url: packages/anghami-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.anghami.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/anghami
- group: auth
  href: https://artifacts.apis.io/anghami/security/anghami-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anghami-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anghami.com/
- group: operate
  title: ''
  type: Support
  url: https://support.anghami.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anghami.com/legal
- group: commercial
  href: https://artifacts.apis.io/anghami/terms/anghami-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anghami-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anghami/eligibility/anghami-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anghami-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anghami/ai-preferences/anghami-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anghami-ai-preferences.yml
coverage:
  checked: 2026-09-23
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found at the API host.
  evidence:
  - status: 204
    url: https://api.anghami.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-23'
description: Anghami is a leading music streaming platform in the Middle East and North Africa, offering a vast library of songs, podcasts, and curated playlists. Users can enjoy personalized recommendations, high‑quality audio, and offline listening across multiple devices. The service provides both free ad‑supported and premium subscription tiers, catering to a diverse audience of music lovers and creators.
layout: provider
modified: '2026-09-23'
name: Anghami
nav: Providers
network: true
overview: 'Anghami is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Streaming, Middle East, North-Africa, and Entertainment.


  Anghami''s developer surface includes support and 12 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anghami/anghami-2026-10-11T094040.png
security:
- kind: domain-security
  name: Anghami Domain Security
  slug: anghami-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anghami
tags:
- Music
- Streaming
- Middle East
- North-Africa
- Entertainment
website: https://www.anghami.com/
---
