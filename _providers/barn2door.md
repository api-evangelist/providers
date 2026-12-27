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
- group: auth
  href: https://artifacts.apis.io/barn2door/security/barn2door-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barn2door-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.barn2door.com
- group: company
  title: ''
  type: Blog
  url: https://www.barn2door.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.barn2door.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.barn2door.com/signup/seller
- group: start
  title: ''
  type: Login
  url: https://app.barn2door.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.barn2door.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.barn2door.com/legal#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barn2door.com/legal#privacy
- group: build
  title: ''
  type: Integrations
  url: https://www.barn2door.com/integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Barn2Door-Inc
- group: commercial
  href: https://artifacts.apis.io/barn2door/terms/barn2door-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barn2door-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barn2door/privacy/barn2door-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barn2door-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barn2door/eligibility/barn2door-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barn2door-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/barn2door/ai-preferences/barn2door-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/barn2door-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/barn2door/data-license/barn2door-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barn2door-data-license.yml
created: '2026-07-17'
description: Barn2Door is a Seattle-based commerce and business-management platform purpose-built for independent farmers and local food producers. It gives farms an online store, order and subscription management, inventory tracking, delivery and pickup logistics, integrated payments, and built-in marketing and customer-relationship tools, consolidating the systems a farm needs to sell direct-to-consumer and wholesale into a single dashboard. Barn2Door connects to partners including Mailchimp, QuickBooks Online, Stripe, Avalara, Shippo, Routific, Squarespace, and Facebook, but does not publish a public developer API or documentation portal at this time.
image: https://static1.squarespace.com/static/5bc4da9c2727be232b242b1d/t/65806a6f0f038c1e7c9a44c4/1702914671916/B2D_Registered_Logo_Color.png?format=1500w
layout: provider
modified: '2026-07-18'
name: Barn2Door
nav: Providers
network: true
overview: 'Barn2Door is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Food, E-Commerce, and Farm Management.


  Barn2Door''s developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barn2door/barn2door-2026-07-25T202407.png
security:
- kind: domain-security
  name: Barn2Door Domain Security
  slug: barn2door-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barn2door
tags:
- Company
- Agriculture
- Food
- E-Commerce
- Farm Management
- Local Food
- Payments
- Logistics
- Software-as-a-Service
website: https://www.barn2door.com
---
