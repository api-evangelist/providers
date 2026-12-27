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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/healthfinder/security/healthfinder-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/healthfinder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthfinder/well-known/healthfinder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/healthfinder-security.txt
- group: agent
  href: https://artifacts.apis.io/healthfinder/well-known/healthfinder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthfinder-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthfinder/hosts/healthfinder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthfinder-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthfinder/vendors/healthfinder-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthfinder-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odphp.health.gov/our-work/national-health-initiatives/health-literacy/consumer-health-content/free-web-content/apis-developers/terms-use
- group: start
  title: ''
  type: SignUp
  url: https://odphp.health.gov/news/202405/register-today-nyss-coaching-webinar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odphp.health.gov/policy/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://odphp.health.gov/news/202302/heart-health
- group: company
  title: ''
  type: Blog
  url: https://odphp.health.gov/news/blog/2018/01/evaluating-pathways-safer-opioid-use-online-training
- group: auth
  href: https://artifacts.apis.io/healthfinder/security/healthfinder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthfinder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthfinder/security/healthfinder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthfinder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odphp.health.gov/myhealthfinder
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: error
    url: https://api.health.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: MyHealthfinder is a public health information portal operated by the U.S. Department of Health and Human Services. It provides trusted, evidence‑based guidance on preventive services, screenings, vaccinations, and healthy lifestyle choices for individuals and families. Users can explore health conditions, find recommended check‑ups, and access resources to support wellness across the lifespan.
layout: provider
modified: '2026-12-03'
name: MyHealthfinder
nav: Providers
network: true
overview: 'MyHealthfinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Government, Public Health, and Preventive-Services.


  MyHealthfinder''s developer surface includes signup flow, engineering blog, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 12.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 13.9
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/healthfinder/healthfinder-2026-12-08T214046.png
security:
- kind: domain-security
  name: MyHealthfinder Domain Security
  slug: healthfinder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyHealthfinder Vulnerability Disclosure
  slug: healthfinder-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: healthfinder
tags:
- Company
- Health
- Government
- Public Health
- Preventive-Services
website: https://odphp.health.gov/myhealthfinder
---
