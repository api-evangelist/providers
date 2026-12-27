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
  type: BlogRSS
  url: https://ascentxmedical.com/feed/
- group: other
  href: https://artifacts.apis.io/ascentx-medical/hosts/ascentx-medical-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ascentx-medical-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ascentxmedical.com/news/
- group: start
  title: ''
  type: Login
  url: https://ascentxmedical.com/login/
- group: auth
  href: https://artifacts.apis.io/ascentx-medical/security/ascentx-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ascentx-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ascentxmedical.com
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, or documentation host provides a machine-readable contract.
  evidence:
  - status: 404
    url: https://api.ascentxmedical.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: AscentX Medical, Inc. is a regenerative medicine company focused on advanced soft tissue engineering and injectable autologous tissue therapies. The company aims to improve quality of life for aging populations by developing innovative regenerative treatments that restore tissue function and vitality. It offers technology services, contract manufacturing, and literature on its research and development efforts.
layout: provider
modified: '2026-10-06'
name: AscentX Medical
nav: Providers
network: true
overview: AscentX Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regenerative Medicine, Tissue Engineering, Healthcare, and Biotechnology.
random_paper: 2
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ascentx-medical/ascentx-medical-2026-10-11T100513.png
security:
- kind: domain-security
  name: AscentX Medical Domain Security
  slug: ascentx-medical-domain-security
  summary_line: TLSv1.3
slug: ascentx-medical
tags:
- Company
- Regenerative Medicine
- Tissue Engineering
- Healthcare
- Biotechnology
website: https://ascentxmedical.com
---
