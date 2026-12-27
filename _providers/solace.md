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
  type: About
  url: https://www.solace.health/about
- group: company
  title: ''
  type: Website
  url: https://www.solace.health
- group: company
  title: ''
  type: Blog
  url: https://www.solace.health/blog
- group: operate
  title: ''
  type: Support
  url: https://www.solace.health/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.solace.health/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.solace.health/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.solace.health/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solace.health
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solace-health
- group: auth
  href: https://artifacts.apis.io/solace/security/solace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solace-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/solace/terms/solace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solace/privacy/solace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solace/eligibility/solace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solace/ai-preferences/solace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/solace/data-license/solace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/solace-data-license.yml
created: '2026-07-17'
description: Solace Health is a US healthcare navigation company that connects patients with human patient advocates and care coordinators whose services are covered by insurance, including Medicare. Through solace.health and the app.solace.health member portal, patients are matched with an advocate who helps them understand diagnoses, prepare for appointments, coordinate care, manage bills, and navigate the healthcare system. Solace is a consumer-facing healthcare service company; as of this profile it does not publish a public developer program, API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solace.png
layout: provider
modified: '2026-07-21'
name: Solace
nav: Providers
network: true
overview: 'Solace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Patient Advocacy, and Care Navigation.


  Solace''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solace/solace-2026-09-02T160103.png
security:
- kind: domain-security
  name: Solace Domain Security
  slug: solace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: solace
tags:
- Company
- Health
- Healthcare
- Patient Advocacy
- Care Navigation
- Medicare
- Consumer Health
website: https://www.solace.health
---
