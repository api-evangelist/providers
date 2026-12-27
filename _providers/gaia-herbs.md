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
- description: GraphQL API for Gaia Herbs product and content data.
  name: Gaia Herbs GraphQL API
  slug: gaia-herbs-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gaia-herbs/llms/gaia-herbs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gaia-herbs-llms.txt
- group: agent
  href: https://artifacts.apis.io/gaia-herbs/well-known/gaia-herbs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gaia-herbs-well-known.yml
- group: other
  href: https://artifacts.apis.io/gaia-herbs/hosts/gaia-herbs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaia-herbs-hosts.yml
- group: other
  href: https://artifacts.apis.io/gaia-herbs/vendors/gaia-herbs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gaia-herbs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gaiaherbs.com/pages/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.gaiaherbs.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gaiaherbs.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gaiaherbs.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://www.gaiaherbs.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.gaiaherbs.com/
- group: auth
  href: https://artifacts.apis.io/gaia-herbs/security/gaia-herbs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaia-herbs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaiaherbs.com/
created: '2026-12-02'
description: Gaia Herbs is a leading provider of organic herbal supplements and plant‑based wellness products. Founded in 2001 and based in Brevard, North Carolina, the company focuses on scientifically‑backed, sustainably sourced botanicals to support health and vitality. Their product line includes herbal extracts, tinctures, capsules, powders, and teas targeting immunity, stress, digestion, and overall well‑being. Gaia Herbs operates an e‑commerce platform, offers educational resources, and maintains a commitment to transparency, quality, and environmental stewardship.
layout: provider
modified: '2026-12-02'
name: Gaia Herbs
nav: Providers
network: true
overview: 'Gaia Herbs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Herbal Supplements, Wellness, Organic, and E-Commerce.


  Gaia Herbs'' developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 71.4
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
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/gaia-herbs/gaia-herbs-2026-12-08T211248.png
security:
- kind: domain-security
  name: Gaia Herbs Domain Security
  slug: gaia-herbs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gaia-herbs
tags:
- Company
- Herbal Supplements
- Wellness
- Organic
- E-Commerce
website: https://www.gaiaherbs.com/
---
