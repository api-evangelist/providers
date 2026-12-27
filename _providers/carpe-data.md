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
- group: agent
  href: https://artifacts.apis.io/carpe-data/llms/carpe-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carpe-data-llms.txt
- group: other
  href: https://artifacts.apis.io/carpe-data/hosts/carpe-data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carpe-data-hosts.yml
- group: other
  href: https://artifacts.apis.io/carpe-data/vendors/carpe-data-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carpe-data-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carpe.io/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://carpe.io/resources/press/
- group: other
  title: ''
  type: Leadership
  url: https://carpe.io/leadership/
- group: company
  title: ''
  type: Blog
  url: https://carpe.io/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.carpe.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carpe
- group: auth
  href: https://artifacts.apis.io/carpe-data/security/carpe-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carpe-data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carpe.io/
coverage:
  checked: '2026-11-15'
  detail: The provider website renders documentation via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://carpe.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Carpe provides an AI‑native decision platform for property & casualty insurers, offering solutions such as claims reasoning, fraud detection, underwriting automation, and loss control. Their suite includes Carpe Claims, Minerva AI, online injury alerts, investigative reports, and AI‑driven case management, serving carriers worldwide to improve speed, quality, and cost of insurance operations.
image: https://carpe.io/og/default.jpg
layout: provider
modified: '2026-11-15'
name: Carpe
nav: Providers
network: true
overview: 'Carpe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Artificial Intelligence, Claims, Data, and Platform.


  Carpe''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 16.6
      score: 7.8
      weight: 0.15
    base: 8.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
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
  name: Carpe Domain Security
  slug: carpe-data-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carpe-data
tags:
- Insurance
- Artificial Intelligence
- Claims
- Data
- Platform
website: https://carpe.io/
---
