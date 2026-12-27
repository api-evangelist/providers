---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server providing AI tools for regulatory affairs
  name: RegAffairs AI MCP
  slug: regaffairs-ai-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/regaffairsai-com/plans/regaffairsai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regaffairsai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/regaffairsai-com/llms/regaffairsai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regaffairsai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/regaffairsai-com/mcp/regaffairsai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/regaffairsai-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/regaffairsai-com/well-known/regaffairsai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regaffairsai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/regaffairsai-com/hosts/regaffairsai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regaffairsai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/regaffairsai-com/vendors/regaffairsai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regaffairsai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://regaffairsai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regaffairsai.com/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://regaffairsai.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://regaffairsai.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://regaffairsai.com/integrations/claude
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RegAffairsAI
- group: auth
  href: https://artifacts.apis.io/regaffairsai-com/security/regaffairsai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regaffairsai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regaffairsai.com/
created: '2026-11-22'
description: RegAffairs AI provides AI‑driven regulatory affairs solutions, offering cited answers from over 420 official source sites across 48 jurisdictions. The platform aggregates 160 M+ regulatory records, covering pharmaceuticals, food, chemicals, medical devices, cosmetics, pesticides, and more. Users can ask questions and receive verifiable, source‑linked answers, with AI assistance that surpasses generic models. The service includes industry overviews, pricing plans, and integration guides for Claude and ChatGPT.
image: https://regaffairsai.com/og.png?v=1485
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.regaffairsai.com requiring OAuth.
  name: RegAffairs AI MCP Server
  slug: regaffairsai-com-mcp-yml
modified: '2026-11-22'
name: RegAffairs AI
nav: Providers
network: true
overview: 'RegAffairs AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Regulatory, Data, Compliance, and Healthcare.


  RegAffairs AI''s developer surface includes pricing, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: RegAffairs AI Plans Pricing
  plan_count: 3
  slug: regaffairsai-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 21.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 21.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RegAffairs AI Domain Security
  slug: regaffairsai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: regaffairsai-com
tags:
- Artificial Intelligence
- Regulatory
- Data
- Compliance
- Healthcare
website: https://regaffairsai.com/
---
