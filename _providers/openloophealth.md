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
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/company/openloop/
- group: company
  title: ''
  type: Website
  url: https://openloophealth.com/
- group: company
  title: ''
  type: Blog
  url: https://openloophealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://openloophealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openloophealth.com/website-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openloophealth.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/openloophealth/security/openloophealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openloophealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/openloophealth/terms/openloophealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openloophealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openloophealth/privacy/openloophealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openloophealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openloophealth/eligibility/openloophealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openloophealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openloophealth/ai-preferences/openloophealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openloophealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openloophealth/data-license/openloophealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openloophealth-data-license.yml
created: '2026-07-17'
description: OpenLoop Health is a Des Moines, Iowa-based white-label telehealth infrastructure company that powers virtual care for digital health companies, health plans, diagnostic labs, retailers and pharmacies, and hospitals and health systems. Its platform bundles a nationwide clinician network (covering all 50 states and more than 500,000 patient visits per month), provider staffing, licensing and credentialing, payer coverage and revenue cycle management, diagnostic imaging, regulatory and legal support, and practice management, with AI-powered clinical operations across synchronous and asynchronous care. OpenLoop delivers its capabilities through EHR integrations and protocol-specific API integrations offered to partners via sales; as of this profile there is no publicly published API specification, SDK, developer portal, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openloophealth.png
layout: provider
modified: '2026-07-20'
name: OpenLoop Health
nav: Providers
network: true
overview: 'OpenLoop Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Electronic Health Records.


  OpenLoop Health''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openloophealth/openloophealth-2026-08-07T190614.png
security:
- kind: domain-security
  name: OpenLoop Health Domain Security
  slug: openloophealth-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: openloophealth
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Electronic Health Records
- Clinician Network
- Revenue Cycle Management
- White Label
website: https://openloophealth.com/
---
