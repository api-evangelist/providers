---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://storehub.com
- group: docs
  title: ''
  type: Documentation
  url: https://care.storehub.com/en/
- group: operate
  title: ''
  type: Support
  url: https://www.storehub.com/my/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storehub.com/my/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.storehub.com/my/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.storehub.com/my/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://redirect.storehubhq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.storehub.com/my/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.storehub.com/my/privacy-policy
- group: auth
  href: https://artifacts.apis.io/storehub/authentication/storehub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storehub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/storehub/security/storehub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storehub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/storehub/llms/storehub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storehub-llms.txt
- group: commercial
  href: https://artifacts.apis.io/storehub/terms/storehub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/storehub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/storehub/privacy/storehub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/storehub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/storehub/eligibility/storehub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/storehub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/storehub/data-license/storehub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/storehub-data-license.yml
created: '2026-07-17'
description: StoreHub is Southeast Asia's leading all-in-one cloud-based point-of-sale (POS) and business-management platform. Founded in 2013 and headquartered in Malaysia, it powers over 18,000 restaurants, retailers, and service-based businesses across Malaysia, the Philippines, and Thailand. The platform bundles POS, inventory management, multi-location management, employee management, reporting and analytics, QR Order & Pay, e-invoicing (LHDN/BIR compliant), loyalty and cashback, SMS marketing (Engage), Beep Delivery online ordering, a branded webstore, and marketplace and food-delivery integrations. StoreHub exposes a private, partner-gated REST API for custom integrations (dedicated API access is an Enterprise-tier feature); credentials are issued by Customer Care on request and there is no public OpenAPI specification or self-serve developer portal.
image: https://framerusercontent.com/images/inCzE8S5A4pU0LnQwXwR2NnU3I4.png
layout: provider
modified: '2026-07-21'
name: StoreHub
nav: Providers
network: true
overview: 'StoreHub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Retail, Restaurant, and Inventory.


  StoreHub''s developer surface includes documentation, support, pricing, engineering blog, signup flow, authentication, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 20.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/storehub/storehub-2026-09-02T160928.png
security:
- kind: authentication
  name: StoreHub Authentication
  slug: storehub-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StoreHub Domain Security
  slug: storehub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storehub
tags:
- Company
- Point-of-Sale
- Retail
- Restaurant
- Inventory
- Payments
- E-Commerce
- Loyalty
- Southeast Asia
- Small Business
website: https://storehub.com
---
