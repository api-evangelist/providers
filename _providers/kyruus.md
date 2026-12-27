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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kyruus/well-known/kyruus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kyruus-well-known.yml
- group: other
  href: https://artifacts.apis.io/kyruus/hosts/kyruus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kyruus-hosts.yml
- group: other
  href: https://artifacts.apis.io/kyruus/vendors/kyruus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kyruus-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kyruushealth.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kyruushealth.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://kyruushealth.com/news/
- group: auth
  href: https://artifacts.apis.io/kyruus/security/kyruus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kyruus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kyruushealth.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://kyruushealth.com/
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Kyruus Health provides a care access platform that connects patients with providers, offering provider search, scheduling, and analytics APIs to improve healthcare access and efficiency. The company serves health systems, medical groups, and health plans, integrating with major EHRs such as Epic, Cerner, and Athenahealth.
image: https://kyruushealth.com/wp-content/uploads/2024/01/KH-Featured-Image.png
layout: provider
modified: '2026-12-05'
name: Kyruus Health
nav: Providers
network: true
overview: Kyruus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Provider Data Management, Healthcare APIs, EHR Integration, Patient Scheduling, and Digital Check‑In.
random_paper: 11
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kyruus/kyruus-2026-12-08T223719.png
security:
- kind: domain-security
  name: Kyruus Health Domain Security
  slug: kyruus-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kyruus
tags:
- Provider Data Management
- Healthcare APIs
- EHR Integration
- Patient Scheduling
- Digital Check‑In
- Health Plan Solutions
- Care Access Platform
website: https://kyruushealth.com/
---
