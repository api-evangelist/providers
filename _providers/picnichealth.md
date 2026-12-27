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
  url: https://picnichealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rdocs.picnichealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rdocs.picnichealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://rdocs.picnichealth.com/reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://rdocs.picnichealth.com/articles/PicnicHealth.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/picnichealth
- group: company
  title: ''
  type: Blog
  url: https://picnichealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://picnichealth.com/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://picnichealth.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.picnichealth.com/onboard/account/get-started
- group: start
  title: ''
  type: Login
  url: https://app.picnichealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picnic.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picnic.ai/privacy-policy
- group: build
  href: https://artifacts.apis.io/picnichealth/packages/picnichealth-packages.yml
  title: ''
  type: Packages
  url: packages/picnichealth-packages.yml
- group: build
  href: https://artifacts.apis.io/picnichealth/packages/picnichealth-packages.yml
  title: ''
  type: SDKs
  url: packages/picnichealth-packages.yml
- group: agent
  href: https://artifacts.apis.io/picnichealth/llms/picnichealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picnichealth-llms.txt
- group: auth
  href: https://artifacts.apis.io/picnichealth/security/picnichealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picnichealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/picnichealth/terms/picnichealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picnichealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picnichealth/privacy/picnichealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picnichealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/picnichealth/eligibility/picnichealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picnichealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/picnichealth/ai-preferences/picnichealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/picnichealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/picnichealth/data-license/picnichealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picnichealth-data-license.yml
created: '2026-07-17'
description: PicnicHealth is a patient-first digital health platform, founded in 2014, that gathers a person's complete medical history from every point of care into one organized timeline, layers on an AI health assistant (PicnicAI) and a virtual clinical team to help members understand and act on their care, and — with patient consent — turns de-identified records into OMOP-compliant real-world data for life-science and HEOR research. Records are encrypted, patient-owned, and never shared without permission. PicnicHealth does not publish a public REST/OpenAPI developer API; its programmatic surface is a first-party R package that analyzes delivered research datasets mapped to RxNorm/SNOMED/LOINC. Backed by Amplify Partners, Felicis, Lux Capital, and Slow Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/picnichealth.png
layout: provider
modified: '2026-07-20'
name: PicnicHealth
nav: Providers
network: true
overview: 'PicnicHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Biology, Health, Medical Records, and Real-World Data.


  PicnicHealth''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 23.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/picnichealth/picnichealth-2026-09-02T151230.png
security:
- kind: domain-security
  name: PicnicHealth Domain Security
  slug: picnichealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: picnichealth
tags:
- Company
- Digital Biology
- Health
- Medical Records
- Real-World Data
- Real-World Evidence
- HEOR
- OMOP
- Life Sciences
- Healthcare
website: https://picnichealth.com
---
