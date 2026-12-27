---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/upkid/security/upkid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upkid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upkid.com/
- group: company
  title: ''
  type: Blog
  url: https://www.upkid.com/blog
- group: operate
  title: ''
  type: Support
  url: https://upkid.zendesk.com/hc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upkid.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upkid.com/legal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.upkid.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.upkid.com/select-account
- group: agent
  href: https://artifacts.apis.io/upkid/llms/upkid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upkid-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://www.upkid.com/reference/changelog
- group: commercial
  href: https://artifacts.apis.io/upkid/terms/upkid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upkid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upkid/privacy/upkid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upkid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upkid/eligibility/upkid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upkid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upkid/ai-preferences/upkid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upkid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upkid/data-license/upkid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upkid-data-license.yml
created: '2026-07-17'
description: Upkid is a childcare staffing marketplace that connects early childhood programs such as daycares and preschools with qualified, pre-vetted substitute and full-time teachers. Programs post shifts and roles while educators find flexible teaching opportunities through the Upkid web and mobile apps, with an ATS-style Hiring Hub for full-time childcare hiring. Upkid operates across metro areas in Georgia, Utah, and Arizona and is a Techstars portfolio company. Upkid publishes no public API or developer portal; its web app is a client of a Firebase backend.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upkid.png
layout: provider
modified: '2026-07-21'
name: Upkid
nav: Providers
network: true
overview: 'Upkid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Childcare, Education, Staffing, and Marketplace.


  Upkid''s developer surface includes engineering blog, support, signup flow, API reference, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 14.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upkid/upkid-2026-09-02T165030.png
security:
- kind: domain-security
  name: Upkid Domain Security
  slug: upkid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upkid
tags:
- Company
- Childcare
- Education
- Staffing
- Marketplace
- Hiring
- Early Childhood Education
- Recruiting
- Software-as-a-Service
website: https://www.upkid.com/
---
