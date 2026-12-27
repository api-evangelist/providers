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
- description: API documentation for In-House Health platform
  name: In-House Health API
  slug: in-house-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/in-house-health/hosts/in-house-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/in-house-health-hosts.yml
- group: auth
  href: https://artifacts.apis.io/in-house-health/security/in-house-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/in-house-health-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.inhouse.health/pr-blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inhouse.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inhouse.health/terms
coverage:
  checked: '2026-11-29'
  detail: The developer portal at https://app.inhouse.health returns HTML shells for spec URLs and no machine‑readable OpenAPI document is available.
  evidence:
  - status: 404
    url: https://app.inhouse.health/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: In-House Health provides an AI-driven nurse scheduling platform that helps modern nursing teams improve sustainability, reduce costs, and increase staff satisfaction. Their solution offers predictive automatic scheduling, skill‑mix optimization, and real‑time adjustments for hospitals, skilled‑nursing facilities, and other healthcare providers. The company emphasizes restoring sustainability to nursing through technology, delivering measurable time and cost savings while enhancing patient outcomes.
layout: provider
modified: '2026-11-29'
name: In-House Health
nav: Providers
network: true
overview: 'In-House Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Nurse Scheduling, and Automation.


  In-House Health''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/in-house-health/in-house-health-2026-12-08T220237.png
security:
- kind: domain-security
  name: In-House Health Domain Security
  slug: in-house-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: in-house-health
tags:
- Company
- Artificial Intelligence
- Healthcare
- Nurse Scheduling
- Automation
---
