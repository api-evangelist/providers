---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/skyselect/plans/skyselect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skyselect-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://skyselect.com/
- group: other
  title: ''
  type: Product
  url: https://www.skyselect.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.skyselect.com/plans
- group: company
  title: ''
  type: Blog
  url: https://www.skyselect.com/insights
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.skyselect.com/
- group: start
  title: ''
  type: Login
  url: https://app.skyselect.com/db/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skyselect.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skyselect.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/skyselect/authentication/skyselect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skyselect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skyselect/security/skyselect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyselect-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skyselect/well-known/skyselect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyselect-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/skyselect/terms/skyselect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skyselect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skyselect/privacy/skyselect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skyselect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skyselect/eligibility/skyselect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skyselect-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skyselect/data-license/skyselect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skyselect-data-license.yml
created: '2026-07-17'
description: SkySelect is an AI-powered aircraft parts procurement platform for airlines, MROs (maintenance, repair and overhaul providers), and aircraft lessors. Founded in 2017 and headquartered in San Francisco, it operates an eProcurement-as-a-Service platform that automates sourcing, purchasing, and order tracking for aviation materials. Rather than a listings-based marketplace, buyers submit a demand list and SkySelect's specialised procurement AI automatically issues RFQs to a global network of 3,000+ verified suppliers, having processed more than US$6 billion in transactions. The platform exposes an integration API (inventory sync, RFQ reception, and quote submission) gated behind account login; partners such as Rotabull connect via API Key and Secret credentials generated in Developer Settings. SkySelect is backed by Initialized Capital and raised US$9M in 2026.
image: https://www.skyselect.com/_next/static/images/logo-749bfeaf511d1231670624e18b0090df.svg
layout: provider
modified: '2026-07-21'
name: SkySelect
nav: Providers
network: true
overview: 'SkySelect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Aviation, Procurement, and Supply Chain.


  SkySelect''s developer surface includes pricing, engineering blog, authentication, and 13 more developer resources.'
plans:
- name: SkySelect Plans Pricing
  plan_count: 2
  slug: skyselect-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.0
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
screenshot: https://apis.io/screenshots/skyselect/skyselect-2026-09-02T160032.png
security:
- kind: authentication
  name: SkySelect Authentication
  slug: skyselect-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SkySelect Domain Security
  slug: skyselect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: skyselect
tags:
- Company
- Marketplace
- Aviation
- Procurement
- Supply Chain
- Aircraft Parts
- Artificial Intelligence
- MRO
website: https://skyselect.com/
---
