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
  href: https://artifacts.apis.io/local-holdings-limited/security/local-holdings-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/local-holdings-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uselocal.co
- group: company
  title: ''
  type: Blog
  url: https://www.uselocal.co/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uselocal.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uselocal.co/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@uselocal.co
- group: commercial
  href: https://artifacts.apis.io/local-holdings-limited/terms/local-holdings-limited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/local-holdings-limited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/local-holdings-limited/privacy/local-holdings-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/local-holdings-limited-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/local-holdings-limited/eligibility/local-holdings-limited-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/local-holdings-limited-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/local-holdings-limited/ai-preferences/local-holdings-limited-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/local-holdings-limited-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/local-holdings-limited/data-license/local-holdings-limited-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/local-holdings-limited-data-license.yml
created: '2026-07-17'
description: Local (uselocal.co) is a Gulf Cooperation Council fintech and hospitality-technology company that replaces traditional card terminals with a single QR code guests scan to pay, order, and earn loyalty points instantly. Its pay-at-table, checkout, and remote payment-link flows serve 200+ restaurants, hotels, and hospitals across Bahrain, the UAE, and Saudi Arabia, capturing customer profiles from each transaction and feeding real-time revenue, table-turn, and staff-performance analytics back to venues. Local integrates with regional payment methods (BenefitPay, Apple Pay, Google Pay, all major cards) and POS platforms including Odoo, Oracle, Lightspeed, Square, and Invo. Local Holdings Limited was surfaced as a 500 Global portfolio company and added to the API Evangelist network; no public developer API, documentation, or SDK surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/local-holdings-limited.png
layout: provider
modified: '2026-07-20'
name: Local
nav: Providers
network: true
overview: 'Local is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, QR Payments, and Hospitality.


  Local''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/local-holdings-limited/local-holdings-limited-2026-08-07T183112.png
security:
- kind: domain-security
  name: Local Domain Security
  slug: local-holdings-limited-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: local-holdings-limited
tags:
- Company
- Fintech
- Payments
- QR Payments
- Hospitality
- Loyalty
- Point-of-Sale
- Restaurant
- GCC
website: https://uselocal.co
---
