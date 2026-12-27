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
  href: https://artifacts.apis.io/teamplace/hosts/teamplace-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teamplace-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamplace/vendors/teamplace-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teamplace-vendors.yml
- group: auth
  href: https://artifacts.apis.io/teamplace/security/teamplace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamplace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamplace.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamplace.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.teamplace.com
coverage:
  checked: '2026-12-23'
  detail: The company provides staffing services and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.teamplace.com
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Team Placement is a woman‑owned staffing company based in Alexandria, Virginia, serving the healthcare community since 1983. It connects dental offices, government agencies and medical institutions with qualified professionals, offering dental, travel RDH, and government/medical staffing solutions. The firm emphasizes quality, availability, and consistency, and operates a foundation supporting oral health access.
image: http://static1.squarespace.com/static/64e79d35daa5be6f05255d4a/t/65bbb5eacff60309c4a7c1d4/1706800618975/Primary+-+Team+Placement.jpg?format=1500w
layout: provider
modified: '2026-12-23'
name: Team Placement
nav: Providers
network: true
overview: Team Placement is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, Healthcare, Dental, and Government.
random_paper: 20
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Team Placement Domain Security
  slug: teamplace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamplace
tags:
- Company
- Staffing
- Healthcare
- Dental
- Government
website: https://www.teamplace.com
---
