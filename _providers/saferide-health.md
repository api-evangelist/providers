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
- group: other
  href: https://artifacts.apis.io/saferide-health/hosts/saferide-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saferide-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/saferide-health/vendors/saferide-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saferide-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saferidehealth.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.saferidehealth.com/help-center/members
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saferidehealth.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.saferidehealth.com/login
- group: auth
  href: https://artifacts.apis.io/saferide-health/security/saferide-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saferide-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saferidehealth.com/
coverage:
  checked: '2026-12-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented API guide host.
  evidence:
  - status: 404
    url: https://api.saferidehealth.com/openapi.json
  - status: 404
    url: https://api-guide.saferidehealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: SafeRide Health provides non-emergency medical transportation (NEMT) solutions that connect members, health plans, and transportation networks to ensure reliable access to care. The platform offers a customizable, real‑time visibility system for managing rides, mileage reimbursement, and benefit administration, aiming to improve health outcomes by reducing transportation barriers. Through its integrated technology stack, SafeRide Health supports members, drivers, and providers with seamless access, reporting, and compliance tools.
layout: provider
modified: '2026-12-18'
name: SafeRide Health
nav: Providers
network: true
overview: 'SafeRide Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Healthcare, Non-emergency medical transport, and Platform.


  SafeRide Health''s developer surface includes support and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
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
  name: SafeRide Health Domain Security
  slug: saferide-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saferide-health
tags:
- Transportation
- Healthcare
- Non-emergency medical transport
- Platform
website: https://www.saferidehealth.com/
---
