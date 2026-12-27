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
- group: design
  href: https://artifacts.apis.io/varos/conformance/varos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/varos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/varos/llms/varos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/varos-llms.txt
- group: other
  href: https://artifacts.apis.io/varos/hosts/varos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/varos-hosts.yml
- group: other
  href: https://artifacts.apis.io/varos/vendors/varos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/varos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/varos/security/varos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varos.com
coverage:
  checked: '2026-12-24'
  detail: varos.com is a six-page Base44 marketing site for an AI business-analyst agent that states "No integrations required"; its sitemap and llms.txt list no docs, API or developer pages, /docs renders the app 404 shell, and the only API-shaped surface is an unadvertised platform /mcp route answering 401.
  evidence:
  - status: 200
    url: https://varos.com/sitemap.xml
  - status: 200
    url: https://varos.com/llms.txt
  - status: 200
    url: https://varos.com/docs
  - status: 401
    url: https://varos.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Varos builds AI business analyst agents for enterprise discovery work. Its agent, Arthur, runs short adaptive voice interviews with employees, cross-references answers against existing documents, and turns the results into a private knowledge base, current-state process maps, requirements, fit-gap analysis and cost-saving recommendations for HR teams, retail operators and systems integrators. Backed by Y Combinator and Mosaic. Varos publishes no public API, developer documentation or SDK.
image: https://media.base44.com/images/public/68b559821250b774500d512f/bf2dd9f57_logo.png/v1/fill/w_1200,h_630/bf2dd9f57_logo.png
layout: provider
modified: '2026-12-24'
name: Varos
nav: Providers
network: true
overview: Varos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Business Analysis, and Process Mapping.
random_paper: 35
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Varos Domain Security
  slug: varos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: varos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Business Analysis
- Process Mapping
- Requirements Management
- Knowledge Management
- Enterprise Software
website: https://varos.com
---
