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
- description: API documentation is hosted on zerolongevity.com after redirect from www.bigskyhealth.com. No public machine-readable contract was found.
  name: Big Sky Health API
  slug: big-sky-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bigskyhealth-com/hosts/bigskyhealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigskyhealth-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerolongevity.com:443/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerolongevity.com:443/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bigskyhealth-com/security/bigskyhealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigskyhealth-com-domain-security.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation redirects to zerolongevity.com but provides no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract.
  evidence:
  - status: 404
    url: https://api.zerolongevity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Big Sky Health provides a digital health platform focused on chronic disease management, offering tools for patient monitoring, data analytics, and telehealth integration. The company aims to improve outcomes through personalized care plans and real-time health data sharing between patients, providers, and insurers. Founded with support from Trinity Ventures, Big Sky Health leverages modern cloud infrastructure to deliver scalable health solutions across the United States.
image: https://zerolongevity.com/framer-assets/images/LahjgauHESHlfOouYREz3bAGkME.png
layout: provider
modified: '2026-12-10'
name: Big Sky Health
nav: Providers
network: true
overview: Big Sky Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Digital Health, Chronic Disease, Telehealth, and Data Analytics.
random_paper: 3
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Big Sky Health Domain Security
  slug: bigskyhealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bigskyhealth-com
tags:
- Health
- Digital Health
- Chronic Disease
- Telehealth
- Data Analytics
---
