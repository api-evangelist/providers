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
  url: https://www.crewapp.com/
- group: company
  title: ''
  type: About
  url: https://www.crewapp.com/about
- group: start
  title: ''
  type: SignUp
  url: https://crewapp.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crewapp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crewapp.com/privacy-landing
- group: auth
  href: https://artifacts.apis.io/crew/security/crew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crew-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crew/terms/crew-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crew-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crew/eligibility/crew-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crew-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crew/data-license/crew-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crew-data-license.yml
created: '2026-07-17'
description: Crew is a digital workplace platform for frontline and deskless teams, connecting frontline staff to corporate leadership across distributed workforces. The product bundles real-time team communication and employee engagement, labor optimization and shift scheduling, task execution, culture and recognition, knowledge management, a Command Center for administration and analytics, a compliance and safety suite, and third-party integrations. Crew reports serving more than one million frontline workers across companies including Taco Bell, Wendy's, Planet Fitness, and Harps Foods. It is backed by Greylock and was added to the API Evangelist network as a portfolio lead; no public API, developer portal, or technical documentation surface was found during enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crew.png
layout: provider
modified: '2026-07-18'
name: Crew
nav: Providers
network: true
overview: 'Crew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application, Workforce Management, Frontline, and Communications.


  Crew''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crew/crew-2026-07-25T210731.png
security:
- kind: domain-security
  name: Crew Domain Security
  slug: crew-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crew
tags:
- Company
- Application
- Workforce Management
- Frontline
- Communications
- Scheduling
- Task Management
- Employee Engagement
website: https://www.crewapp.com/
---
