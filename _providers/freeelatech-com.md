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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/freeelatech-com/hosts/freeelatech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeelatech-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeelatech-com/vendors/freeelatech-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeelatech-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freeelatech-com/security/freeelatech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeelatech-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oneda.freeelatech.com/
coverage:
  checked: '2026-11-09'
  detail: API reference endpoint https://thunderroad.freeelatech.com/api requires an Authorization header, returning 401.
  evidence:
  - status: 401
    url: https://thunderroad.freeelatech.com/api
  reason: auth-required
  state: gated
created: '2026-11-08'
description: Freeelatech provides AI‑enhanced persistent context services through its Nova Oneda platform. Nova Oneda offers long‑term memory for Claude, Claude.ai, Claude Desktop, and ChatGPT, enabling decisions, conventions, and context to carry across days, tools, and teammates. The service encrypts data by default, supports team and enterprise workspaces, and requires users to connect their own Anthropic API key for processing. It includes features such as memory usage tracking, team collaboration, and enterprise settings, positioning Freeelatech as a secure, private-by‑default AI memory solution.
layout: provider
modified: '2026-11-08'
name: Freeelatech
nav: Providers
network: true
overview: Freeelatech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Security, Collaboration, and Enterprise.
random_paper: 28
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freeelatech-com/freeelatech-com-2026-12-08T210750.png
security:
- kind: domain-security
  name: Freeelatech Domain Security
  slug: freeelatech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freeelatech-com
tags:
- Artificial Intelligence
- Memory
- Security
- Collaboration
- Enterprise
- Company
website: https://oneda.freeelatech.com/
---
