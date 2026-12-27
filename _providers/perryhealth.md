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
- description: API for Perryhealth's at‑home diabetes care platform
  name: Perryhealth API
  slug: perryhealth-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/perryhealth/hosts/perryhealth-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perryhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/perryhealth/vendors/perryhealth-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perryhealth-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perryhealth.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perryhealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://perryhealth.com/log-in
- group: other
  title: ''
  type: Leadership
  url: https://perryhealth.com/team/maria-pena
- group: start
  title: ''
  type: GettingStarted
  url: https://perryhealth.com/lp/get-started
- group: auth
  href: https://artifacts.apis.io/perryhealth/security/perryhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perryhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perryhealth.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found despite documentation pages.
  evidence:
  - status: 0
    url: https://api.perryhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Perryhealth provides at‑home diabetes care and monitoring, offering a doctor‑led program that includes a connected glucose meter, unlimited testing supplies, personalized wellness plans, and 24/7 support via phone and text. Covered by Medicare, the service aims to help patients manage chronic disease remotely, delivering supplies and continuous clinical guidance to improve health outcomes.
layout: provider
modified: '2026-12-18'
name: Perryhealth
nav: Providers
network: true
overview: 'Perryhealth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Diabetes, Remote Care, and Telehealth.


  Perryhealth''s developer surface includes getting-started guide and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance:
    mcp: unknown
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
  name: Perryhealth Domain Security
  slug: perryhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: perryhealth
tags:
- Company
- Health
- Diabetes
- Remote Care
- Telehealth
website: https://perryhealth.com
---
