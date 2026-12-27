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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 22.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/foodnotes-org/mcp/foodnotes-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foodnotes-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/foodnotes-org/well-known/foodnotes-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foodnotes-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/foodnotes-org/hosts/foodnotes-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodnotes-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodnotes-org/vendors/foodnotes-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodnotes-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foodnotes.org/privacy/
- group: auth
  href: https://artifacts.apis.io/foodnotes-org/security/foodnotes-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodnotes-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foodnotes.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://foodex2-atlas.foodnotes.org/mcp
  - status: 401
    url: https://foodex2-encoder.foodnotes.org/mcp
  - status: 200
    url: https://foodnotes.org/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: FoodNotes provides a platform that helps users make more informed dietary decisions by presenting objective, evidence‑based nutrition information. It highlights health outcomes, quantifies confidence in scientific claims, and offers tools like the FoodEx2 Atlas and Encoder to explore food classifications. The service aims to reduce bias in nutrition research and empower users to ask better health questions.
layout: provider
mcp_servers:
- description: Remote MCP server at foodex2-atlas.foodnotes.org.
  name: FoodNotes MCP Server
  slug: foodnotes-org-mcp-yml
modified: '2026-11-08'
name: FoodNotes
nav: Providers
network: true
overview: FoodNotes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nutrition, Health, Food, Data, and Tools.
random_paper: 30
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 6.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foodnotes-org/foodnotes-org-2026-12-08T210355.png
security:
- kind: domain-security
  name: FoodNotes Domain Security
  slug: foodnotes-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foodnotes-org
tags:
- Nutrition
- Health
- Food
- Data
- Tools
website: https://foodnotes.org/
---
