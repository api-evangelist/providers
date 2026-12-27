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
- group: company
  title: ''
  type: Website
  url: https://sa.sideup.co
- group: auth
  href: https://artifacts.apis.io/voo/security/voo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/voo/llms/voo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voo-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sa.sideup.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://sa.sideup.co/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://portal.sideup.co/register/getting-started
- group: start
  title: ''
  type: Login
  url: https://portal.sideup.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sa.sideup.co/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sa.sideup.co/privacy-policy-2/
created: '2026-07-17'
description: VOO was an Egyptian logistics marketplace that rebranded as SideUp in December 2022, relocating its headquarters to Riyadh, Saudi Arabia. SideUp is a fully integrated courier marketplace that lets e-commerce businesses ship locally and globally from one dashboard, connecting merchants with multiple courier services alongside payment gateways, shipping API integration, warehousing, and fulfillment, with plugins for Shopify, Salla, and OpenCart. Backed by 500 Global, Launch Africa VC, Riyadh Angels, and Alex Angels ($1.2M seed). No public developer portal or API documentation is published as of July 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voo.png
layout: provider
modified: '2026-07-21'
name: VOO (now SideUp)
nav: Providers
network: true
overview: 'VOO (now SideUp) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Shipping, E-Commerce, and Delivery.


  VOO (now SideUp)''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - middle-east
    - north-africa
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voo/voo-2026-09-02T170235.png
security:
- kind: domain-security
  name: VOO (now SideUp) Domain Security
  slug: voo-domain-security
  summary_line: TLSv1.3
slug: voo
tags:
- Company
- Logistics
- Shipping
- E-Commerce
- Delivery
- Fulfillment
- Couriers
- Saudi Arabia
- Egypt
website: https://sa.sideup.co
---
