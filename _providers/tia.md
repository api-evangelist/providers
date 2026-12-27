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
  href: https://artifacts.apis.io/tia/security/tia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tia-domain-security.yml
- group: company
  title: Tia Website
  type: Website
  url: https://asktia.com/
- group: build
  title: Tia on GitHub (AskTia)
  type: GitHubOrganization
  url: https://github.com/AskTia
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://asktia.com/privacy-policy/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://asktia.com/terms-of-use/
- group: start
  title: Member Sign Up
  type: SignUp
  url: https://member.asktia.com/signup/
- group: start
  title: Member Portal
  type: Login
  url: https://member.asktia.com/
- group: operate
  title: Contact Tia
  type: Support
  url: https://asktia.com/contact/
- group: agent
  href: https://artifacts.apis.io/tia/llms/tia-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/tia-llms.txt
- group: auth
  href: https://artifacts.apis.io/tia/security/tia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tia-domain-security.yml
- group: other
  title: ''
  type: CareTeam
  url: https://asktia.com/care-team/
- group: other
  title: ''
  type: Locations
  url: https://asktia.com/locations/
- group: other
  title: ''
  type: Membership
  url: https://asktia.com/membership/
- group: other
  title: ''
  type: Outcomes
  url: https://asktia.com/article/2024-Outcomes-Report/
- group: company
  title: ''
  type: Careers
  url: https://asktia.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asktia/
- group: auth
  href: https://artifacts.apis.io/tia/security/tia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tia-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tia/terms/tia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tia/privacy/tia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tia/eligibility/tia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tia/ai-preferences/tia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tia/data-license/tia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tia-data-license.yml
created: '2026-07-17'
description: Tia is a women's healthcare company that operates in-person clinics and a virtual care platform, bringing primary care, gynecology, mental health, and wellness services into one connected care experience. Founded in 2017 and backed by Canaan Partners, Tia runs clinics in New York, Los Angeles, San Francisco, and Phoenix, offers virtual visits across multiple states, and partners with health systems. Tia is a consumer healthcare provider and does not publish a public developer portal, API documentation, or client SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tia.png
layout: provider
modified: '2026-07-21'
name: Tia
nav: Providers
network: true
overview: 'Tia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Women''s Health, Primary Care, and Gynecology.


  Tia''s developer surface includes signup flow, support, and 20 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.1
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
screenshot: https://apis.io/screenshots/tia/tia-2026-06-20T195331.png
security:
- kind: domain-security
  name: Tia Domain Security
  slug: tia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tia
tags:
- Company
- Healthcare
- Women's Health
- Primary Care
- Gynecology
- Telehealth
- Mental Health
website: https://asktia.com/
---
