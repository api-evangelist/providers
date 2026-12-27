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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free-tier AI tools directory API
  name: Baipiaoji API
  slug: baipiaoji-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/baipiaoji-com/rules/baipiaoji-com-rules.yml
  title: ''
  type: Spectral
  url: rules/baipiaoji-com-rules.yml
- group: design
  href: https://artifacts.apis.io/baipiaoji-com/errors/baipiaoji-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/baipiaoji-com-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/baipiaoji-com/plans/baipiaoji-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baipiaoji-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/baipiaoji-com/conformance/baipiaoji-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/baipiaoji-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/baipiaoji-com/llms/baipiaoji-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baipiaoji-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/baipiaoji-com/mcp/baipiaoji-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baipiaoji-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/baipiaoji-com/well-known/baipiaoji-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baipiaoji-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/baipiaoji-com/hosts/baipiaoji-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baipiaoji-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/baipiaoji-com/vendors/baipiaoji-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baipiaoji-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://baipiaoji.com/ai-solo/compare/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://baipiaoji.com/pricing
- group: start
  href: https://developers.cloudflare.com/workers-ai/
  title: ''
  type: DeveloperPortal
  url: https://developers.cloudflare.com/workers-ai/?utm_source=baipiaoji
- group: auth
  href: https://artifacts.apis.io/baipiaoji-com/security/baipiaoji-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baipiaoji-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baipiaoji.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://baipiaoji.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://baipiaoji.com/.well-known/skills/index.json
created: '2026-10-29'
description: baipiaoji-com operates a Chinese-language platform that aggregates free AI tools, quota comparisons, and practical toolboxes for developers and end‑users. The site curates AI services, provides detailed usage limits, commercial terms, and offers a catalog of over 700 third‑party tools with verified free tiers. It also hosts a developer API directory, guides on integrating AI models, and resources for building agents and MCP (Machine‑Centric Platforms). The platform emphasizes transparency, source verification, and regular updates to ensure users can quickly find cost‑effective AI solutions.
layout: provider
mcp_servers:
- description: Remote MCP server at baipiaoji.com.
  name: baipiaoji-com MCP Server
  slug: baipiaoji-com-mcp-yml
modified: '2026-10-29'
name: baipiaoji-com
nav: Providers
network: true
overview: 'baipiaoji-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tools, Directory, and Chinese.


  The baipiaoji-com catalog on APIs.io includes 1 Spectral governance ruleset.


  baipiaoji-com''s developer surface includes support, pricing, and 14 more developer resources.'
plans:
- name: baipiaoji-com Plans Pricing
  plan_count: 2
  slug: baipiaoji-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: baipiaoji-com API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: baipiaoji-com-rules
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/baipiaoji-com/baipiaoji-com-2026-11-03T121524.png
security:
- kind: domain-security
  name: baipiaoji-com Domain Security
  slug: baipiaoji-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: baipiaoji-com
tags:
- Company
- Artificial Intelligence
- Tools
- Directory
- Chinese
website: https://baipiaoji.com/
---
