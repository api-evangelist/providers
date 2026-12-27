---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/omnee/plans/omnee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omnee-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://omnee.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://omnee.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omnee.ai/terms-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omnee.ai/terms-privacy-policy
- group: auth
  href: https://artifacts.apis.io/omnee/security/omnee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnee-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/omnee/terms/omnee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/omnee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/omnee/privacy/omnee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omnee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/omnee/eligibility/omnee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/omnee-eligibility.yml
created: '2026-07-17'
description: Omnee (Omnee AI) is a Techstars-backed startup providing an AI-powered customer care platform built for residential homebuilders. It pairs a per-home digital "home twin" data record with a personalized, multilingual AI assistant that handles buyer support and warranty management 24/7, claiming to increase warranty-department capacity by over 60%. Products are sold per-home (Warranty Triage, AI Customer Care, and an Enterprise Partner tier with custom integrations). The company operates a marketing and product website but does not publish a public developer API, developer portal, or API documentation; this profile was enriched from its public site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omnee.png
layout: provider
modified: '2026-07-20'
name: Omnee
nav: Providers
network: true
overview: 'Omnee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Homebuilding, and Real Estate.


  Omnee''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Omnee Plans Pricing
  plan_count: 3
  slug: omnee-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnee/omnee-2026-08-07T190141.png
security:
- kind: domain-security
  name: Omnee Domain Security
  slug: omnee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omnee
tags:
- Company
- Artificial Intelligence
- Customer Service
- Homebuilding
- Real Estate
- Warranty
- Software-as-a-Service
- Conversational AI
website: https://omnee.ai/
---
