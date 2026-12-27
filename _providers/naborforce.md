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
  href: https://artifacts.apis.io/naborforce/security/naborforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naborforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naborforce.com/
- group: company
  title: ''
  type: Blog
  url: https://naborforce.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://signup.naborforce.com/
- group: start
  title: ''
  type: Login
  url: https://client.naborforce.com/login
- group: operate
  title: ''
  type: Support
  url: https://naborforce.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naborforce.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naborforce.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/naborforce/terms/naborforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naborforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naborforce/privacy/naborforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naborforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naborforce/eligibility/naborforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naborforce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/naborforce/ai-preferences/naborforce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/naborforce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/naborforce/data-license/naborforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/naborforce-data-license.yml
created: '2026-07-17'
description: Naborforce is an on-demand home care and companionship platform that connects older adults with vetted, friendly local helpers called "Nabors" for non-medical assistance such as errands, rides to appointments, meal preparation, light housekeeping, technology help, and social companionship. Families and older adults book help on demand through the Naborforce website and iOS/Android apps on a pay-as-you-go basis with no long-term contracts. Naborforce is a Techstars-backed company and was added to the API Evangelist network as a company profile. As of this enrichment pass Naborforce operates as a consumer-facing (B2C) service and publishes no public developer API, developer portal, OpenAPI specification, SDKs, or technical integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/naborforce.png
layout: provider
modified: '2026-07-20'
name: Naborforce
nav: Providers
network: true
overview: 'Naborforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Care, Aging, Senior Care, and Caregiving.


  Naborforce''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 10.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naborforce/naborforce-2026-08-07T184600.png
security:
- kind: domain-security
  name: Naborforce Domain Security
  slug: naborforce-domain-security
  summary_line: TLSv1.3 · DMARC
slug: naborforce
tags:
- Company
- Home Care
- Aging
- Senior Care
- Caregiving
- On-Demand Services
- Health
- Marketplace
website: https://naborforce.com/
---
