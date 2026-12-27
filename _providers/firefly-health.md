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
api_count: 1
apis:
- description: Private first-party HTTP API that backs the Firefly Health member web app and iOS/Android apps. Observed at https://api-prod.firefly.health with an /api/v2/ base path referenced by the members.firefly
  name: Firefly Health Member API
  slug: member-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/firefly-health/security/firefly-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firefly-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/firefly-health/conformance/firefly-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firefly-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/firefly-health/lifecycle/firefly-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/firefly-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/firefly-health/llms/firefly-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firefly-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.fireflyhealth.com/
- group: other
  title: ''
  type: Forge
  url: https://forgeglobal.com/firefly-health_stock/
- group: company
  title: ''
  type: About
  url: https://www.fireflyhealth.com/about
- group: other
  title: ''
  type: HowItWorks
  url: https://www.fireflyhealth.com/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://members.firefly.health/signup/user-type
- group: start
  title: ''
  type: Login
  url: https://members.firefly.health/
- group: operate
  title: ''
  type: Support
  url: https://www.fireflyhealth.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.fireflyhealth.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.fireflyhealth.com/blog/newsroom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fireflyhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fireflyhealth.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.fireflyhealth.com/hipaa
- group: commercial
  title: ''
  type: PriceTransparency
  url: https://www.fireflyhealth.com/pricing-transparency
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fireflyhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firefly-health/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCkF9UhfHCuMvTtj8O_Jfv2Q
- group: company
  title: ''
  type: Careers
  url: https://www.fireflyhealth.com/careers
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/firefly-health-telemedicine/id1396647655
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.fireflyhealth2
- group: commercial
  href: https://artifacts.apis.io/firefly-health/terms/firefly-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/firefly-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/firefly-health/privacy/firefly-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/firefly-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/firefly-health/compliance/firefly-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/firefly-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/firefly-health/eligibility/firefly-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/firefly-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/firefly-health/ai-preferences/firefly-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/firefly-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/firefly-health/data-license/firefly-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/firefly-health-data-license.yml
created: '2026-08-01'
description: 'Firefly Health is a virtual-first primary care practice and clinically integrated health plan founded in 2016 and headquartered in Watertown, Massachusetts. Members get a dedicated care team - a primary care physician, nurse practitioner, health guide and behavioral health specialist - reachable by chat and video through the Firefly Health app, backed by the Firefly Nearby network for in-person, at-home and specialty care. Firefly sells an employer-sponsored alternative health plan alongside its virtual primary care service, and in 2025 became the first national primary care practice to earn NCQA Virtual Care Accreditation. Firefly publishes no public developer program, portal, documentation or specification: the member web and mobile apps are served by a private first-party API at api-prod.firefly.health under an /api/v2/ base path. Included Health signed an agreement to acquire Firefly Health in July 2026.'
image: https://cdn.sanity.io/images/xgbrv2vi/production/4095bfda2782d4ea0e578f21c79132dfa867ffac-1200x630.png?w=1200&h=630
layout: provider
modified: '2026-08-01'
name: Firefly Health
nav: Providers
network: true
overview: 'Firefly Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Plans, Virtual Care, and Primary Care.


  Firefly Health''s developer surface includes signup flow, support, FAQ, engineering blog, YouTube channel, and 24 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 12.1
      score: 14.3
      weight: 0.15
    base: 22.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/firefly-health/firefly-health-2026-08-07T165314.png
security:
- kind: domain-security
  name: Firefly Health Domain Security
  slug: firefly-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: firefly-health
tags:
- Company
- Healthcare
- Health Plans
- Virtual Care
- Primary Care
- Telehealth
- Health Insurance
- Employee Benefits
- Digital Health
website: https://www.fireflyhealth.com/
---
