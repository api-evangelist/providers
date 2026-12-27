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
  href: https://artifacts.apis.io/reshop/security/reshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reshop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reshop.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reshop.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reshop.com/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/reshop/terms/reshop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reshop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reshop/privacy/reshop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reshop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reshop/eligibility/reshop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reshop-eligibility.yml
created: '2026-07-17'
description: Reshop (Reshop US, Inc.) is a fintech company that provides instant refunds for e-commerce returns. When a shopper initiates a return at a partner retailer, Reshop pays out the refund immediately rather than making the customer wait for the item to ship back and be processed, delivering funds to the original payment method, a debit card, or a bank account. Reshop partners with clothing and lifestyle brands such as Volcom, RVCA, Vince Camuto, and Roxy, operates in the United States, and offers iOS and Android mobile apps. The company is backed by Matrix Partners. This profile was added to the API Evangelist network as a portfolio lead; Reshop publishes no public developer or API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reshop.png
layout: provider
modified: '2026-07-20'
name: Reshop
nav: Providers
network: true
overview: Reshop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Refunds, and E-Commerce.
random_paper: 17
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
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
screenshot: https://apis.io/screenshots/reshop/reshop-2026-09-02T153533.png
security:
- kind: domain-security
  name: Reshop Domain Security
  slug: reshop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reshop
tags:
- Company
- Fintech
- Payments
- Refunds
- E-Commerce
- Returns
website: https://reshop.com
---
