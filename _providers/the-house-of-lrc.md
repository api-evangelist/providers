---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://thehouseoflrc.com'', ''status'': 301, ''note'': ''declared website redirects to https://thegoodmanbrand.com/ — a different registrable domain (thehouseoflrc.com -> thegoodmanbrand.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://thehouseoflrc.com
- group: company
  title: ''
  type: Blog
  url: https://thehouseoflrc.com/blogs/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thehouseoflrc.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thehouseoflrc.com/policies/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://thehouseoflrc.com/account/login
- group: agent
  href: https://artifacts.apis.io/the-house-of-lrc/well-known/the-house-of-lrc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-house-of-lrc-well-known.yml
- group: auth
  href: https://artifacts.apis.io/the-house-of-lrc/security/the-house-of-lrc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-house-of-lrc-domain-security.yml
created: '2026-07-17'
description: The House of LR&C (Love, Respect & Care) is a Seattle-based, mission-driven direct-to-consumer fashion company founded in 2020 by Russell Wilson, Ciara, and retail veteran Christine Day. A Certified B Corporation, it operates a portfolio of apparel brands including Good Man Brand, LITA by Ciara, and Human Nation, donating 3% of net revenue to the Why Not You Foundation. It was surfaced as a portfolio company of Lightspeed Venture Partners and added to the API Evangelist network. Its public commerce runs on Shopify; the company publishes no first-party developer API, SDKs, or developer documentation. The only machine-readable surface on the storefront host is Shopify's platform-level Customer Account API OIDC discovery document.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-house-of-lrc.png
layout: provider
modified: '2026-07-21'
name: The House Of LR&C
nav: Providers
network: true
overview: 'The House Of LR&C is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Retail, and E-Commerce.


  The House Of LR&C''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-house-of-lrc/the-house-of-lrc-2026-09-02T163348.png
security:
- kind: domain-security
  name: The House Of LR&C Domain Security
  slug: the-house-of-lrc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: the-house-of-lrc
tags:
- Company
- Fashion
- Apparel
- Retail
- E-Commerce
- Direct to Consumer
- Consumer
- Shopify
- B Corporation
- Sustainability
website: https://thehouseoflrc.com
---
