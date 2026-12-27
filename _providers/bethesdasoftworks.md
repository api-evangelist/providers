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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 11.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bethesda.net integration APIs at api.bethesda.net, documented on docs.bethesda.net, an internal 'Bethesda.net - Integration Documentation Site' that requires an Active Directory login or an access-req
  name: Bethesda API
  slug: bethesda-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://bethesda.net/en-US/news
- group: agent
  href: https://artifacts.apis.io/bethesdasoftworks/llms/bethesdasoftworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bethesdasoftworks-llms.txt
- group: agent
  href: https://artifacts.apis.io/bethesdasoftworks/well-known/bethesdasoftworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bethesdasoftworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/bethesdasoftworks/hosts/bethesdasoftworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bethesdasoftworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/bethesdasoftworks/vendors/bethesdasoftworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bethesdasoftworks-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bethesda.net/news
- group: operate
  title: ''
  type: Support
  url: https://help.bethesda.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bethesda.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://documents.bethesda.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://documents.bethesda.net/terms-of-service
- group: auth
  href: https://artifacts.apis.io/bethesdasoftworks/security/bethesdasoftworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bethesdasoftworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bethesda.net
coverage:
  checked: '2026-11-12'
  detail: docs.bethesda.net answers 403 with a 'Please login to continue' Active Directory login page for the 'Bethesda.net - Integration Documentation Site' (access by request ticket), and api.bethesda.net serves only an HTML shell for every path, including /openapi.json.
  evidence:
  - status: 403
    url: https://docs.bethesda.net/
  - status: 200
    url: https://api.bethesda.net/openapi.json
  reason: partner-login
  state: gated
created: '2026-09-28'
description: Bethesda Softworks is an American video game publisher based in Rockville, Maryland, known for popular franchises such as The Elder Scrolls, Fallout, and Doom. Founded in 1986, the company develops and publishes games across multiple platforms, operating a digital storefront at bethesda.net and supporting a vibrant community of players worldwide.
layout: provider
modified: '2026-11-12'
name: Bethesda Softworks
nav: Providers
network: true
overview: 'Bethesda Softworks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Video Games, Publishers, and Bethesda.


  Bethesda Softworks'' developer surface includes engineering blog, support, documentation, and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 10.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bethesdasoftworks/bethesdasoftworks-2026-10-11T101959.png
security:
- kind: domain-security
  name: Bethesda Softworks Domain Security
  slug: bethesdasoftworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bethesdasoftworks
tags:
- Company
- Gaming
- Video Games
- Publishers
- Bethesda
website: https://bethesda.net
---
