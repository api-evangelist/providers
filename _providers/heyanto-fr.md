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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Antò platform offering management tools for food artisans.
  name: Antò API
  slug: ant-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/heyanto-fr/llms/heyanto-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyanto-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/heyanto-fr/mcp/heyanto-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heyanto-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/heyanto-fr/well-known/heyanto-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heyanto-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/heyanto-fr/hosts/heyanto-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heyanto-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/heyanto-fr/vendors/heyanto-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heyanto-fr-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://heyanto.fr/fr/login
- group: company
  title: ''
  type: Blog
  url: https://blog.heyanto.fr
- group: auth
  href: https://artifacts.apis.io/heyanto-fr/security/heyanto-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyanto-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyanto.fr/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI or gRPC contracts were found.
  evidence:
  - status: 200
    url: https://heyanto.fr/documentation.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Antò is a SaaS platform offering comprehensive management software for food artisans, including bakeries, charcuteries, fromeries, and catering businesses. It provides tools for recipe management, inventory tracking, order processing, HACCP compliance, invoicing, and AI‑assisted assistance. The solution features a free 15‑day trial, tiered pricing for teams of 1‑5 staff, and integrations with popular AI assistants like Claude and ChatGPT via an open MCP connector.
image: https://heyanto.fr/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.heyanto.fr.
  name: Antò – Logiciel de gestion pour les artisans alimentaires MCP Server
  slug: heyanto-fr-mcp-yml
modified: '2026-11-11'
name: Antò – Logiciel de gestion pour les artisans alimentaires
nav: Providers
network: true
overview: 'Antò – Logiciel de gestion pour les artisans alimentaires is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food Tech, Software-as-a-Service, Inventory, HACCP, and Artificial Intelligence.


  Antò – Logiciel de gestion pour les artisans alimentaires'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 9.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Antò – Logiciel de gestion pour les artisans alimentaires Domain Security
  slug: heyanto-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heyanto-fr
tags:
- Food Tech
- Software-as-a-Service
- Inventory
- HACCP
- Artificial Intelligence
website: https://heyanto.fr/
---
