---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Shot List Template Agentic Access
  operation_count: 3
  slug: shotlisttemplate-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://shotlisttemplate.com
  baseurl_source: declared
  description: The Calculate API from Shot List Template, for calculate.
  name: Shot List Template Calculate API
  slug: shotlisttemplate-com-calculate-api
- baseURL: https://shotlisttemplate.com
  baseurl_source: declared
  description: The Mcp API from Shot List Template, for mcp.
  name: Shot List Template MCP API
  slug: shotlisttemplate-com-mcp-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/shotlisttemplate-com/mcp/shotlisttemplate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shotlisttemplate-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shotlisttemplate-com/agentic-access/shotlisttemplate-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shotlisttemplate-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shotlisttemplate-com/plans/shotlisttemplate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shotlisttemplate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shotlisttemplate-com/rules/shotlisttemplate-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shotlisttemplate-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/shotlisttemplate-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shotlisttemplate-com/conventions/shotlisttemplate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shotlisttemplate-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/shotlisttemplate-com/lifecycle/shotlisttemplate-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shotlisttemplate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shotlisttemplate-com/conformance/shotlisttemplate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shotlisttemplate-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/shotlisttemplate-com/overlays/shotlisttemplate-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shotlisttemplate-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shotlisttemplate-com/llms/shotlisttemplate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shotlisttemplate-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shotlisttemplate-com/a2a/shotlisttemplate-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shotlisttemplate-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/shotlisttemplate-com/hosts/shotlisttemplate-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shotlisttemplate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shotlisttemplate-com/vendors/shotlisttemplate-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shotlisttemplate-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shotlisttemplate-com/security/shotlisttemplate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shotlisttemplate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shotlisttemplate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shotlisttemplate.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shotlisttemplate.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://shotlisttemplate.com/contact/
- group: company
  title: ''
  type: About
  url: https://shotlisttemplate.com/about/
created: '2026-12-23'
description: Shot List Template (shotlisttemplate.com) is a free, no-sign-up shot list maker and set of downloadable Excel, CSV and PDF production templates for film and video crews, students and photographers. Alongside the browser tool it publishes the Film Shot List Planner API, a free deterministic calculator that validates film/video shot codes, sizes and lenses and estimates total runtime, setup minutes and on-set shoot hours, exposed as a REST endpoint, a stateless MCP JSON-RPC endpoint and an A2A agent card.
image: https://shotlisttemplate.com/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at shotlisttemplate.com over streamable HTTP.
  name: Shot List Template MCP server
  slug: shot-list-template-mcp-server
modified: '2026-12-23'
name: Shot List Template
nav: Providers
network: true
overview: 'Shot List Template publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Calculate API and MCP API. Tagged areas include Film Production, Shot List, Templates, and Video Production.


  The Shot List Template catalog on APIs.io includes 1 Spectral governance ruleset.


  Shot List Template''s developer surface includes support and 18 more developer resources.'
plans:
- name: Shot List Template Plans Pricing
  plan_count: 1
  slug: shotlisttemplate-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Shot List Template Rate Limits
  slug: shotlisttemplate-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Shot List Template API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: shotlisttemplate-com-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 52.6
    developer_ergonomics: 6.4
    discoverability: 66.7
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Shot List Template Domain Security
  slug: shotlisttemplate-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: plan-shot-list
  slug: shotlisttemplate-com-plan-shot-list
  url: https://artifacts.apis.io/shotlisttemplate-com/skills/shotlisttemplate-com-plan-shot-list.md
slug: shotlisttemplate-com
tags:
- Film Production
- Shot List
- Templates
- Video Production
website: https://shotlisttemplate.com/
---
