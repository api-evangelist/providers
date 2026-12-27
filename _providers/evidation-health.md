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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/evidation-health/security/evidation-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/evidation-health-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://evidation.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/evidation-health/well-known/evidation-health-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evidation-health-security.txt
- group: auth
  href: https://artifacts.apis.io/evidation-health/security/evidation-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidation-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evidation-health/well-known/evidation-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evidation-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/evidation-health/llms/evidation-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evidation-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://evidation.com/
- group: other
  title: ''
  type: Platform
  url: https://evidation.com/for-customers/our-platform
- group: company
  title: ''
  type: Blog
  url: https://evidation.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.evidation.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evidation.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidation.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://evidation.com/join-research
- group: start
  title: ''
  type: Login
  url: https://my.evidation.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evidation-health
- group: operate
  title: ''
  type: Contact
  url: https://evidation.com/contact
- group: company
  title: ''
  type: Press
  url: https://evidation.com/newsroom
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/evidation-health_stock/
- group: commercial
  href: https://artifacts.apis.io/evidation-health/terms/evidation-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evidation-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evidation-health/privacy/evidation-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evidation-health-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/evidation-health/ai-preferences/evidation-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evidation-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evidation-health/data-license/evidation-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evidation-health-data-license.yml
created: '2026-08-01'
description: Evidation Health is a San Mateo, California digital health company, founded in 2012, that measures health in everyday life and runs permissioned real-world data research at scale. Its consumer app and platform — Achievement — rewards members for connecting wearables, apps and health records, and its enterprise Research & Engagement Platform gives life-sciences, payer, government and non-profit customers eConsent and onboarding, ePRO and survey capture, passive and active device monitoring, program analytics, and participant education. Evidation combines data from sources including Apple Health, Fitbit, Garmin, Dexcom and EHR/claims records (via a partnership with 1upHealth's FHIR-based Patient Connect, and with HealthVerity), and has enabled 175+ virtual real-world studies and 70+ peer-reviewed publications. Evidation publishes no public developer program, API documentation, or machine-readable API contract; its programmatic surfaces are the member app backend and enterprise
  data deliveries, neither of which is publicly documented.
image: https://cdn.prod.website-files.com/61faadbd3ec7085e2c97a896/6238b3daff9fc61e0ccf7e1e_logo-evidation.svg
layout: provider
modified: '2026-08-01'
name: Evidation Health
nav: Providers
network: true
overview: 'Evidation Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Real-World Data.


  Evidation Health''s developer surface includes engineering blog, support, signup flow, and 19 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evidation-health/evidation-health-2026-08-07T165048.png
security:
- kind: domain-security
  name: Evidation Health Domain Security
  slug: evidation-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Evidation Health Vulnerability Disclosure
  slug: evidation-health-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: evidation-health
tags:
- Company
- Health
- Healthcare
- Digital Health
- Real-World Data
- Clinical Research
- Wearables
- Patient Engagement
- Life Sciences
- Health Data
website: https://evidation.com/
---
