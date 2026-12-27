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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.rupifi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.rupifi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.rupifi.com/bnpl/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.rupifi.com/api
- group: design
  title: ''
  type: Webhooks
  url: https://developers.rupifi.com/webhooks/Lead-Webhook
- group: start
  title: ''
  type: Login
  url: https://app.rupifi.com/
- group: operate
  title: ''
  type: Support
  url: https://www.rupifi.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rupifi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rupifi.com/privacy
- group: auth
  href: https://artifacts.apis.io/rupifi/security/rupifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rupifi-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rupifi/terms/rupifi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rupifi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rupifi/privacy/rupifi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rupifi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rupifi/eligibility/rupifi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rupifi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rupifi/ai-preferences/rupifi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rupifi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rupifi/data-license/rupifi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rupifi-data-license.yml
created: '2026-07-17'
description: Rupifi is an India-based B2B payments and embedded-credit fintech that lets marketplaces, distributors, and brands offer their SME and retailer buyers a line of credit and Buy Now, Pay Later (BNPL) at checkout, with flexible 15/30/45/60/90-day repayment terms. Its platform connects three parties — anchors (brands/platforms), merchants (borrowers/retailers), and lenders — through digital onboarding, real-time credit assessment, and embedded B2B checkout. Products include B2B Credit (line of credit) and B2B Checkout, integrated by partners via the Rupifi developer portal and BNPL API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rupifi.png
layout: provider
modified: '2026-07-21'
name: Rupifi
nav: Providers
network: true
overview: 'Rupifi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Buy Now Pay Later, Embedded Finance, and B2B Payments.


  Rupifi''s developer surface includes documentation, API reference, support, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rupifi/rupifi-2026-09-02T154219.png
security:
- kind: domain-security
  name: Rupifi Domain Security
  slug: rupifi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rupifi
tags:
- Company
- Fintech
- Buy Now Pay Later
- Embedded Finance
- B2B Payments
- Lending
- India
website: https://www.rupifi.com/
---
