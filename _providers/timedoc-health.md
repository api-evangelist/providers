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
- description: API documentation referenced from the Get Started page. No machine‑readable contract discovered.
  name: TimeDoc Health API
  slug: timedoc-health-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/timedoc-health/llms/timedoc-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timedoc-health-llms.txt
- group: other
  href: https://artifacts.apis.io/timedoc-health/hosts/timedoc-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/timedoc-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/timedoc-health/vendors/timedoc-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/timedoc-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.timedochealth.com/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.timedochealth.com/privacy_policy
- group: company
  title: ''
  type: Newsroom
  url: https://timedochealth.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://timedochealth.com/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.timedochealth.com/
- group: auth
  href: https://artifacts.apis.io/timedoc-health/security/timedoc-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timedoc-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timedochealth.com/
coverage:
  checked: '2026-12-23'
  detail: Get Started page provides documentation but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://timedochealth.com/get-started/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TimeDoc Health is a chronic care management company that provides tech‑enabled services to help healthcare organizations deliver care management programs at scale. Their solutions include virtual care management, remote patient monitoring, advanced primary care management, and behavioral health monitoring. TimeDoc partners with community health centers, medical groups, health systems, and health plans to integrate EHRs, coordinate care, and improve patient outcomes through scalable, technology‑driven processes.
image: https://timedochealth.com/wp-content/uploads/2023/04/featured-timedochealth-color-white.png
layout: provider
modified: '2026-12-23'
name: TimeDoc Health
nav: Providers
network: true
overview: 'TimeDoc Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Chronic Care, Virtual Care, Remote Patient Monitoring, and Health IT.


  TimeDoc Health''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TimeDoc Health Domain Security
  slug: timedoc-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: timedoc-health
tags:
- Healthcare
- Chronic Care
- Virtual Care
- Remote Patient Monitoring
- Health IT
website: https://timedochealth.com/
---
