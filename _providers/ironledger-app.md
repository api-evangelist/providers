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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IronLedger Agentic Access
  operation_count: 2
  slug: ironledger-app-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.ironledger.app
  baseurl_source: declared
  description: The Tools API from IronLedger — 1 operation(s) for tools.
  name: IronLedger Tools API
  slug: ironledger-app-tools-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/ironledger-app/capabilities/ironledger-app-capability-edges.yml
  title: IronLedger Business Capability Map
  type: CapabilityMap
  url: capabilities/ironledger-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ironledger-app/agentic-access/ironledger-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ironledger-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ironledger-app/plans/ironledger-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironledger-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ironledger-app/rules/ironledger-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ironledger-app-rules.yml
- group: agent
  href: https://artifacts.apis.io/ironledger-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ironledger-app/errors/ironledger-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ironledger-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ironledger-app/conformance/ironledger-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironledger-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ironledger-app/llms/ironledger-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironledger-app-llms.txt
- group: other
  href: https://artifacts.apis.io/ironledger-app/a2a/ironledger-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ironledger-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ironledger-app/mcp/ironledger-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironledger-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ironledger-app/well-known/ironledger-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironledger-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ironledger-app/hosts/ironledger-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironledger-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironledger-app/vendors/ironledger-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironledger-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironledger.app/terms
- group: operate
  title: ''
  type: Support
  url: https://www.ironledger.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ironledger.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ironledger.app/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ajdearmer
- group: company
  title: ''
  type: Blog
  url: https://www.ironledger.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ironledger.app/getting-started/install-and-sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ironledger.app/
- group: auth
  href: https://artifacts.apis.io/ironledger-app/security/ironledger-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironledger-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ironledger.app/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ironledger.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ironledger.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ironledger.app/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.ironledger.app/.well-known/agent-skills/index.json
created: '2026-11-12'
description: IronLedger is a free strength‑training app that logs workouts, provides built‑in programs, and offers transparent load recommendations with reasoning. Users can import programs, track sets with RPE or RIR, and keep data portable without subscription.
image: https://www.ironledger.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.ironledger.app.
  name: IronLedger MCP Server
  slug: ironledger-app-mcp-yml
modified: '2026-11-12'
name: IronLedger
nav: Providers
network: true
overview: 'IronLedger publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Tools API. Tagged areas include Fitness, Health, Workouts, Strength Training, and Free App.


  The IronLedger catalog on APIs.io includes 1 Spectral governance ruleset.


  IronLedger''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: IronLedger Plans Pricing
  plan_count: 1
  slug: ironledger-app-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: IronLedger API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: ironledger-app-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 8.7
    discoverability: 85.0
    operational_transparency: 4.8
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ironledger-app/ironledger-app-2026-12-08T221315.png
security:
- kind: domain-security
  name: IronLedger Domain Security
  slug: ironledger-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ironledger-app-calc-one-rep-max
  slug: ironledger-app-calc-one-rep-max
  url: https://artifacts.apis.io/ironledger-app/skills/ironledger-app-calc-one-rep-max.md
slug: ironledger-app
tags:
- Fitness
- Health
- Workouts
- Strength Training
- Free App
- Company
website: https://www.ironledger.app/
---
