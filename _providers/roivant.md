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
  url: https://roivant.com
- group: company
  title: ''
  type: About
  url: https://roivant.com/about/company
- group: company
  title: ''
  type: Blog
  url: https://investor.roivant.com/news-events/press-releases
- group: company
  title: ''
  type: Investors
  url: https://investor.roivant.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roivant.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roivant.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/roivant/security/roivant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roivant-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/roivant/terms/roivant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roivant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roivant/privacy/roivant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roivant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roivant/eligibility/roivant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roivant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roivant/ai-preferences/roivant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roivant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roivant/data-license/roivant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roivant-data-license.yml
created: '2026-07-17'
description: 'Roivant Sciences Ltd. (Nasdaq: ROIV) is a commercial-stage biopharmaceutical holding company that accelerates the development and commercialization of medicines through its distinctive "Vant" model, a network of nimble, focused subsidiary companies such as Immunovant, Priovant, and Pulmovant. Founded in 2014, Roivant advances a pipeline spanning immunology, dermatology, and other therapeutic areas, and has delivered multiple FDA approvals and Phase 3 trial successes. Roivant is a company profile in the API Evangelist network; it operates a corporate and investor web presence but publishes no public developer API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roivant.png
layout: provider
modified: '2026-07-21'
name: Roivant
nav: Providers
network: true
overview: 'Roivant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Biopharmaceutical, Pharmaceuticals, and Drug Development.


  Roivant''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/roivant/roivant-2026-09-02T154056.png
security:
- kind: domain-security
  name: Roivant Domain Security
  slug: roivant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roivant
tags:
- Company
- Health Tech
- Biopharmaceutical
- Pharmaceuticals
- Drug Development
- Life Sciences
- Immunology
website: https://roivant.com
---
