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
api_count: 1
apis:
- description: API for Exokinetics devices and data
  name: Exokinetics API
  slug: exokinetics-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/exokinetics/llms/exokinetics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exokinetics-llms.txt
- group: agent
  href: https://artifacts.apis.io/exokinetics/well-known/exokinetics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exokinetics-well-known.yml
- group: other
  href: https://artifacts.apis.io/exokinetics/hosts/exokinetics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exokinetics-hosts.yml
- group: other
  href: https://artifacts.apis.io/exokinetics/vendors/exokinetics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exokinetics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gozeen.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/exokinetics/security/exokinetics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exokinetics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gozeen.com
- group: docs
  title: ''
  type: Documentation
  url: https://gozeen.com/pages/our-story
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gozeen.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gozeen.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://gozeen.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://gozeen.com/blogs/newsletter
created: '2026-12-01'
description: Exokinetics is a mobility technology company that designs and manufactures the Zeen sit‑to‑stand mobility device, aiming to restore independence and movement for people with mobility challenges. The company was founded by Garrett Brown and Chris Fawcet and is based in the United States.
image: http://gozeen.com/cdn/shop/files/EXO_ShopifyShopify-1200x628_f60c9286-34d0-4f40-b1e1-a2e60dabcd9f.png?v=1632214653
layout: provider
modified: '2026-12-01'
name: Exokinetics
nav: Providers
network: true
overview: 'Exokinetics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Healthcare, Device, and Technology.


  Exokinetics'' developer surface includes documentation, support, engineering blog, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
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
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exokinetics Domain Security
  slug: exokinetics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exokinetics
tags:
- Company
- Mobility
- Healthcare
- Device
- Technology
- USA
website: https://gozeen.com
---
