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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/interscope/llms/interscope-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interscope-llms.txt
- group: agent
  href: https://artifacts.apis.io/interscope/well-known/interscope-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/interscope-well-known.yml
- group: other
  href: https://artifacts.apis.io/interscope/hosts/interscope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interscope-hosts.yml
- group: other
  href: https://artifacts.apis.io/interscope/vendors/interscope-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interscope-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://interscope.com/policies/terms-of-sale
- group: operate
  title: ''
  type: Support
  url: https://interscope.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://interscope.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/interscope/security/interscope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interscope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://interscope.com/
created: '2026-12-04'
description: Interscope Records is a major American record label and a subsidiary of Universal Music Group. It operates an online storefront offering music, vinyl records, CDs, cassettes, and exclusive merchandise. The site provides artist catalogs, product collections, and support links, reflecting its role as a consumer-facing music retail platform.
image: http://interscope.com/cdn/shop/files/SCOPE-0127-Logo-GIF-for-Email_SMALL_9d1a8d84-2fb8-42e7-89fa-f67dba933721.gif?v=1690230610
layout: provider
modified: '2026-12-04'
name: Interscope
nav: Providers
network: true
overview: 'Interscope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Retail, Entertainment, Record Label, and E-Commerce.


  Interscope''s developer surface includes support and 8 more developer resources.'
random_paper: 4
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
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/interscope/interscope-2026-12-08T220957.png
security:
- kind: domain-security
  name: Interscope Domain Security
  slug: interscope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interscope
tags:
- Music
- Retail
- Entertainment
- Record Label
- E-Commerce
website: https://interscope.com/
---
