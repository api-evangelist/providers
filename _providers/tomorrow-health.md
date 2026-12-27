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
  href: https://artifacts.apis.io/tomorrow-health/security/tomorrow-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tomorrow-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tomorrowhealth.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tomorrowhealth.com
- group: design
  href: https://artifacts.apis.io/tomorrow-health/lifecycle/tomorrow-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tomorrow-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tomorrow-health/llms/tomorrow-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tomorrow-health-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tomorrow-health
- group: company
  title: ''
  type: Blog
  url: https://resources.tomorrowhealth.com/resource-center
- group: operate
  title: ''
  type: Support
  url: https://resources.tomorrowhealth.com/support
- group: start
  title: ''
  type: SignUp
  url: https://resources.tomorrowhealth.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.tomorrowhealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://9307612.fs1.hubspotusercontent-na1.net/hubfs/9307612/Website%20Files/Privacy%20Policy.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://9307612.fs1.hubspotusercontent-na1.net/hubfs/9307612/Website%20Files/Terms%20of%20Service%20.pdf
- group: company
  title: ''
  type: Careers
  url: https://home.tomorrowhealth.com/careers
- group: commercial
  href: https://artifacts.apis.io/tomorrow-health/terms/tomorrow-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tomorrow-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tomorrow-health/privacy/tomorrow-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tomorrow-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tomorrow-health/eligibility/tomorrow-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tomorrow-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tomorrow-health/ai-preferences/tomorrow-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tomorrow-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tomorrow-health/data-license/tomorrow-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tomorrow-health-data-license.yml
created: '2026-07-17'
description: Tomorrow Health is an AI-powered platform for home-based care that connects providers, payors, and durable medical equipment (DMEPOS) suppliers, using intelligent automation to simplify ordering, routing, and reviewing home healthcare services. Its Horizon Suite includes AI Ordering, AI Fax Intake, and THEA (Tomorrow Health Expert Assistant). Headquartered in New York and backed by a16z, Bond Capital, and Obvious Ventures. No public developer API, SDK, or API documentation is currently published; the customer application is a private authenticated web app.
image: https://dka575ofm4ao0.cloudfront.net/pages-favicon_logos/original/249120/tomorrow_health-favicon-64px.png
layout: provider
modified: '2026-07-21'
name: Tomorrow Health
nav: Providers
network: true
overview: 'Tomorrow Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Care, DMEPOS, and DME.


  Tomorrow Health''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 17.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tomorrow-health/tomorrow-health-2026-09-02T163858.png
security:
- kind: domain-security
  name: Tomorrow Health Domain Security
  slug: tomorrow-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tomorrow-health
tags:
- Company
- Healthcare
- Home Care
- DMEPOS
- DME
- Health Tech
- Care Coordination
- Health Insurance
website: https://tomorrowhealth.com
---
