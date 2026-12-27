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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Xoople's product page describes "making Earth a consumable API" — an Earth data infrastructure layer delivering dated, place-linked measurements derived from its satellite constellation. The documenta
  name: Xoople Earth Data API
  slug: xoople-earth-data-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/xoople/conformance/xoople-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xoople-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xoople/well-known/xoople-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xoople-well-known.yml
- group: other
  href: https://artifacts.apis.io/xoople/hosts/xoople-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xoople-hosts.yml
- group: build
  href: https://artifacts.apis.io/xoople/integrations/xoople-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/xoople-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/xoople/vendors/xoople-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/xoople-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xoople/security/xoople-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xoople-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xoople.com/
- group: company
  title: ''
  type: About
  url: https://www.xoople.com/about-xoople/
- group: other
  title: ''
  type: Product
  url: https://www.xoople.com/product/
- group: company
  title: ''
  type: Blog
  url: https://www.xoople.com/news/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.xoople.com/press-releases/
- group: operate
  title: ''
  type: Support
  url: https://www.xoople.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.xoople.com/current-opportunities/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xoople.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xoople.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xoople
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@xoopleworld
coverage:
  checked: '2026-12-25'
  detail: The product page promises Earth as a "consumable API", but docs.xoople.com and data.xoople.com 307-redirect every path (including /llms.txt and /openapi.json) to a WorkOS AuthKit sign-in, data.xoople.com/api/openapi.json and /api/mcp answer 401 "Sign-in required.", and the public site links no developer portal or signup path.
  evidence:
  - status: 307
    url: https://docs.xoople.com/
  - status: 401
    url: https://data.xoople.com/api/openapi.json
  - status: 401
    url: https://data.xoople.com/api/mcp
  - status: 200
    url: https://www.xoople.com/product/
  reason: auth-required
  state: gated
created: '2026-12-25'
description: Xoople is a Spanish-born Earth data company, founded in 2019, building what it calls Earth's System of Record — an Earth data infrastructure layer built for AI. Using its own Xoople satellite constellation, it turns satellite imagery into business-ready, location-linked measurements delivered as dated, place-linked records in open formats, so enterprises can join physical change on the world's surface to their own business data for analysis, machine learning models and agentic workflows across supply chains, infrastructure, agriculture, risk and resilience.
image: https://www.xoople.com/app/uploads/2026/03/16081_Xoople_WebsiteHeader26_Dark_03_Static-HD.png
layout: provider
modified: '2026-12-25'
name: Xoople
nav: Providers
network: true
overview: 'Xoople is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Earth Observation, Satellite Imagery, Geospatial, and Artificial Intelligence.


  Xoople''s developer surface includes engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Xoople Plans Pricing
  plan_count: 0
  slug: xoople-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Xoople Rate Limits
  slug: xoople-rate-limits
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xoople Domain Security
  slug: xoople-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xoople
tags:
- Company
- Earth Observation
- Satellite Imagery
- Geospatial
- Artificial Intelligence
- Data Infrastructure
- Space
website: https://www.xoople.com/
---
