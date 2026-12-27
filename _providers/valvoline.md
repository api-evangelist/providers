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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/valvoline/well-known/valvoline-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valvoline-well-known.yml
- group: other
  href: https://artifacts.apis.io/valvoline/hosts/valvoline-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/valvoline-hosts.yml
- group: other
  href: https://artifacts.apis.io/valvoline/vendors/valvoline-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/valvoline-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.valvoline.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valvoline.com/privacy-notice/
- group: auth
  href: https://artifacts.apis.io/valvoline/security/valvoline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valvoline-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valvoline
- group: company
  title: ''
  type: Website
  url: https://www.valvoline.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.valvoline.com
  reason: no-developer-program
  state: none
created: '2026-05-05'
description: Valvoline is a global leader in automotive lubricants and services, offering a wide range of products and solutions for vehicle performance and maintenance. With over 150 years of innovation, Valvoline provides oil change services, fuel additives, and industrial lubricants, serving both consumer and commercial markets worldwide. The company operates thousands of service locations and partners with businesses to deliver reliable automotive care and performance solutions.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valvoline.png
layout: provider
modified: '2026-05-05'
name: Valvoline
nav: Providers
network: true
overview: Valvoline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vehicle Services, Oil Change, Automotive Products, and Industrial Equipment.
random_paper: 16
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  previous_composite: 0.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valvoline/valvoline-2026-06-20T200805.png
security:
- kind: domain-security
  name: Valvoline Domain Security
  slug: valvoline-domain-security
  summary_line: TLSv1.3 · DMARC
slug: valvoline
tags:
- Vehicle Services
- Oil Change
- Automotive Products
- Industrial Equipment
website: https://www.valvoline.com
---
