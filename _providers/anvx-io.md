---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'OpenAI-compatible routing endpoint: point an OpenAI client at the base URL with an ANVX token as the API key and ANVX routes each request across LLM providers within configured budgets, caps and failo'
  name: ANVX Routing API
  slug: anvx-routing-api
- description: Local stdio MCP server (PyPI token-economy-intel, MCP registry io.github.tje8x/anvx) exposing tools to connect read-only provider accounts, query spending, detect anomalies and get cost optimisation r
  name: ANVX Token Economy Intelligence MCP Server
  slug: token-economy-intel-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/anvx-io/plans/anvx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anvx-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/anvx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/anvx-io/cli/anvx-io-cli.yml
  title: ''
  type: CLI
  url: cli/anvx-io-cli.yml
- group: other
  href: https://artifacts.apis.io/anvx-io/hosts/anvx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anvx-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/anvx-io/integrations/anvx-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/anvx-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anvx-io/vendors/anvx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/anvx-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/anvx-io/packages/anvx-io-packages.yml
  title: ''
  type: SDKs
  url: packages/anvx-io-packages.yml
- group: build
  href: https://artifacts.apis.io/anvx-io/packages/anvx-io-packages.yml
  title: ''
  type: Packages
  url: packages/anvx-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/anvx-io/security/anvx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anvx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anvx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://anvx.io/docs
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tje8x/anvx
created: '2026-12-24'
description: 'ANVX is a financial autopilot for AI-native companies: it routes LLM traffic through an OpenAI-compatible endpoint at api.anvx.io/v1 to the cheapest model that meets a quality bar within budgets and caps, connects read-only to billing and usage data across AI, cloud, payments, crypto, communications and monitoring providers, and produces accountant-ready monthly, quarterly and annual close packs. It also publishes an open-source local MCP server and OpenClaw skill (Token Economy Intelligence) for querying AI spend from an agent. As of 2026-12-24 the anvx.io site and API host answer HTTP 402 DEPLOYMENT_DISABLED.'
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 8 tools listed.
  name: ANVX Token Economy Intelligence MCP server
  slug: anvx-token-economy-intelligence-mcp-server
modified: '2026-12-24'
name: ANVX
nav: Providers
network: true
overview: 'ANVX is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LLM Routing, FinOps, Cost Management, and MCP.


  ANVX''s developer surface includes CLI, documentation, and 10 more developer resources.'
plans:
- name: ANVX Plans Pricing
  plan_count: 5
  slug: anvx-io-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 61.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ANVX Authentication
  slug: anvx-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ANVX Domain Security
  slug: anvx-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: anvx
  slug: anvx-io-openclaw-skill
  url: https://artifacts.apis.io/anvx-io/skills/anvx-io-openclaw-skill.md
slug: anvx-io
tags:
- Artificial Intelligence
- LLM Routing
- FinOps
- Cost Management
- MCP
- Accounting
- Company
website: https://anvx.io/
---
