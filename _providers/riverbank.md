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
  href: https://artifacts.apis.io/riverbank/hosts/riverbank-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/riverbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/riverbank/vendors/riverbank-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/riverbank-vendors.yml
- group: auth
  href: https://artifacts.apis.io/riverbank/security/riverbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riverbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riverbank.sh/
coverage:
  checked: '2026-12-23'
  detail: www.riverbank.sh is a Lovable-generated single-page shell that renders only the word "RIVERBANK" and serves that same shell for /docs, /pricing, /llms.txt and every other path, api.riverbank.sh does not answer, and the YC listing names no docs, GitHub or API.
  evidence:
  - status: 200
    url: https://www.riverbank.sh/
  - status: 200
    url: https://www.riverbank.sh/docs
  - status: 200
    url: https://www.riverbank.sh/pricing
  - status: 200
    url: https://www.ycombinator.com/companies/riverbank
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Riverbank is an infrastructure cartography company from Y Combinator's Summer 2025 batch, based in San Francisco, that maps system topology, dependencies, interfaces and reachable pathways across heterogeneous environments for IoT security and enterprise teams. Its website is a placeholder page and it publishes no public API, documentation or developer program.
image: https://lovable.dev/opengraph-image-p98pqg.png
layout: provider
modified: '2026-12-23'
name: Riverbank
nav: Providers
network: true
overview: Riverbank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, IoT Security, Enterprise Software, and Artificial Intelligence.
random_paper: 4
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riverbank Domain Security
  slug: riverbank-domain-security
  summary_line: TLSv1.3 · DMARC
slug: riverbank
tags:
- Company
- Infrastructure
- IoT Security
- Enterprise Software
- Artificial Intelligence
- Y Combinator
website: https://www.riverbank.sh/
---
