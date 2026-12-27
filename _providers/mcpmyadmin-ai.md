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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OrionBI provides an OAuth‑protected Model Context Protocol (MCP) server for AI clients to access databases, data sets, and GitHub with audit trails. The docs describe connecting via a custom remote MC
  name: OrionBI MCP
  slug: orionbi-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mcpmyadmin-ai/well-known/mcpmyadmin-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpmyadmin-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpmyadmin-ai/hosts/mcpmyadmin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpmyadmin-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orionbi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orionbi.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://orionbi.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://orionbi.ai/docs
- group: auth
  href: https://artifacts.apis.io/mcpmyadmin-ai/security/mcpmyadmin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpmyadmin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orionbi.ai/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are HTML rendered via JavaScript and no machine‑readable OpenAPI/AsyncAPI spec is available.
  evidence:
  - status: 200
    url: https://orionbi.ai/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: OrionBI provides AI‑built business intelligence dashboards that turn live data from databases, spreadsheets, and data warehouses into interactive visualizations. Users can ask Claude or ChatGPT to create, modify, or explore dashboards via natural language, with the platform handling data connections, refreshes, and sharing. The service offers a free trial, no credit‑card requirement, and supports a wide range of data sources including PostgreSQL, MySQL, Snowflake, BigQuery, and many more. OrionBI aims to simplify business analytics by removing the need for traditional BI tools, SQL writing, or data modeling, delivering insights instantly through conversational AI.
image: https://orionbi.ai/opengraph.jpg?v=4
layout: provider
modified: '2026-11-18'
name: OrionBI
nav: Providers
network: true
overview: 'OrionBI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business Intelligence, Artificial Intelligence, Dashboards, Data Visualization, and No-Code.


  OrionBI''s developer surface includes documentation and 7 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpmyadmin-ai/mcpmyadmin-ai-2026-12-08T230450.png
security:
- kind: domain-security
  name: OrionBI Domain Security
  slug: mcpmyadmin-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mcpmyadmin-ai
tags:
- Business Intelligence
- Artificial Intelligence
- Dashboards
- Data Visualization
- No-Code
website: https://orionbi.ai/
---
