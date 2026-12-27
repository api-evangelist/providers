---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/general-medicine/security/general-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-medicine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generalmedicine.co
- group: operate
  title: ''
  type: Support
  url: https://generalmedicine.co/support/help-center/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://generalmedicine.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generalmedicine.co/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/general-medicine/terms/general-medicine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-medicine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-medicine/privacy/general-medicine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-medicine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-medicine/eligibility/general-medicine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-medicine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/general-medicine/ai-preferences/general-medicine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/general-medicine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/general-medicine/data-license/general-medicine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-medicine-data-license.yml
created: '2026-07-17'
description: General Medicine is a consumer digital-health company building a healthcare storefront for the age of AI, making it delightfully simple to access the best care in the world. Founded by PillPack alumni Elliot Cohen and TJ Parker with CEO Ashwin Muralidharan, the company operates as part telehealth provider, part medical concierge, and part marketplace for browsing and booking medical care, prescriptions, and diagnostic lab testing across more than 35 specialties with board-certified clinicians, transparent pricing, and no waitlists. It is backed by roughly $32M led by Matrix Partners, with BoxGroup, Founder Collective, VXI Capital, and JSL Health Capital participating. General Medicine runs a consumer web storefront (generalmedicine.co) and does not currently publish a public developer API, SDKs, or developer portal.
image: https://generalmedicine.co/logo-gm-white.svg
layout: provider
modified: '2026-07-19'
name: General Medicine
nav: Providers
network: true
overview: 'General Medicine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Healthcare, and Digital Health.


  General Medicine''s developer surface includes support and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-medicine/general-medicine-2026-07-25T215546.png
security:
- kind: domain-security
  name: General Medicine Domain Security
  slug: general-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: general-medicine
tags:
- Company
- Health Tech
- Telehealth
- Healthcare
- Digital Health
- Marketplace
website: https://generalmedicine.co
---
