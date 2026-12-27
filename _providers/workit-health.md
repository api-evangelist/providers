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
  url: https://www.workithealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.workithealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.workithealth.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workithealth.com/insurance/
- group: start
  title: ''
  type: Login
  url: https://app.workithealth.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workithealth.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workithealth.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.workithealth.com/hipaa-notice/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workit-Health
- group: company
  title: ''
  type: Careers
  url: https://www.workithealth.com/careers/
- group: agent
  href: https://artifacts.apis.io/workit-health/llms/workit-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workit-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/workit-health/security/workit-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workit-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/workit-health/terms/workit-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workit-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workit-health/privacy/workit-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workit-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workit-health/eligibility/workit-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workit-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workit-health/ai-preferences/workit-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workit-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workit-health/data-license/workit-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workit-health-data-license.yml
created: '2026-07-17'
description: Workit Health is a 100% virtual addiction-treatment provider delivering telehealth care for opioid use disorder, alcohol use disorder, and kratom/7-OH dependence via mobile app and video visits with licensed clinicians. Care includes FDA-approved medications such as Suboxone (buprenorphine/naloxone) and naltrexone, recovery groups, and asynchronous care-team messaging, serving members across fourteen US states. Backed by Insight Partners and Lux Capital. Workit Health publishes no public developer API, SDKs, or API documentation.
image: https://avatars.githubusercontent.com/u/21694478
layout: provider
modified: '2026-07-21'
name: Workit Health
nav: Providers
network: true
overview: 'Workit Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Telehealth, and Addiction Treatment.


  Workit Health''s developer surface includes engineering blog, support, pricing, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/workit-health/workit-health-2026-09-02T170959.png
security:
- kind: domain-security
  name: Workit Health Domain Security
  slug: workit-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: workit-health
tags:
- Company
- Consumer
- Healthcare
- Telehealth
- Addiction Treatment
- Behavioral Health
- Digital Health
website: https://www.workithealth.com/
---
