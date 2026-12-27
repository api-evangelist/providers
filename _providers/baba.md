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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/baba/security/baba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baba.care/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baba.care/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baba.care/privacy
- group: start
  title: ''
  type: Login
  url: https://baba.care/
- group: operate
  title: ''
  type: Support
  url: mailto:help@callbaba.com
- group: commercial
  href: https://artifacts.apis.io/baba/terms/baba-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baba-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baba/privacy/baba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baba-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baba/eligibility/baba-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baba-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/baba/ai-preferences/baba-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/baba-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/baba/data-license/baba-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/baba-data-license.yml
created: '2026-07-17'
description: Baba Care, Inc. is a healthcare company that provides patient advocacy and care-navigation services for Medicare beneficiaries in the United States. Operating under the tagline "Healthcare simplified," Baba pairs each member with a dedicated advocate who handles their healthcare headaches — coordinating care, benefits, and administrative tasks — with the service covered by Medicare. The member experience is delivered through a login-gated web application at baba.care; the company publishes no public developer or API surface at this time. This profile was surfaced as a portfolio company of General Catalyst and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/baba.png
layout: provider
modified: '2026-07-18'
name: Baba
nav: Providers
network: true
overview: 'Baba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicare, Patient Advocacy, and Care Navigation.


  Baba''s developer surface includes support and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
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
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/baba/baba-2026-07-25T202149.png
security:
- kind: domain-security
  name: Baba Domain Security
  slug: baba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baba
tags:
- Company
- Healthcare
- Medicare
- Patient Advocacy
- Care Navigation
- Health Insurance
- Digital Health
website: https://baba.care/
---
