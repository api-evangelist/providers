---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server a coding agent uses to apply as a publisher, get the script tag and ad-unit markup, check application status, read revenue reporting, adjust ad settings and view payo
  name: Rocket Sloth MCP Server
  slug: rocketsloth-ai-mcp
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/rocketsloth-ai/conformance/rocketsloth-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rocketsloth-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rocketsloth-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/rocketsloth-ai/cli/rocketsloth-ai-cli.yml
  title: ''
  type: CLI
  url: cli/rocketsloth-ai-cli.yml
- group: build
  href: https://artifacts.apis.io/rocketsloth-ai/mcp/rocketsloth-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rocketsloth-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/rocketsloth-ai/integrations/rocketsloth-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rocketsloth-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rocketsloth-ai/plans/rocketsloth-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rocketsloth-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rocketsloth-ai/hosts/rocketsloth-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rocketsloth-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rocketsloth-ai/vendors/rocketsloth-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rocketsloth-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rocketsloth.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rocketsloth.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://rocketsloth.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://rocketsloth.ai/login
- group: auth
  href: https://artifacts.apis.io/rocketsloth-ai/security/rocketsloth-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rocketsloth-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rocketsloth.ai/
- group: start
  title: ''
  type: SignUp
  url: https://rocketsloth.ai/signup
- group: docs
  title: ''
  type: Documentation
  url: https://rocketsloth.ai/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://rocketsloth.ai/connect
- group: docs
  title: ''
  type: Documentation
  url: https://rocketsloth.ai/guides/web-game-ads
coverage:
  checked: '2026-12-20'
  detail: Documentation pages are reachable but no machine‑readable OpenAPI or other contract was found.
  evidence:
  - status: 200
    url: https://rocketsloth.ai/how-it-works
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Rocket Sloth helps builders add display ads to AI-built web apps, tools, games and data sites. A coding agent can use MCP to apply, check setup and read earnings. Previews are unpaid. Paid ads depend on site approval and buyer demand.
layout: provider
mcp_servers:
- description: Remote MCP server at rocketsloth.ai over streamable HTTP requiring an API key; 14 tools listed.
  name: Rocket Sloth MCP server
  slug: rocket-sloth-mcp-server
modified: '2026-12-20'
name: Rocket Sloth
nav: Providers
network: true
overview: 'Rocket Sloth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Artificial Intelligence, Monetization, Platform, and Publishers.


  Rocket Sloth''s developer surface includes CLI, pricing, signup flow, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Rocket Sloth Plans Pricing
  plan_count: 1
  slug: rocketsloth-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 26.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.3
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 65.0
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rocket Sloth Domain Security
  slug: rocketsloth-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: rocketsloth-monetization
  slug: rocketsloth-ai-skill
  url: https://artifacts.apis.io/rocketsloth-ai/skills/rocketsloth-ai-skill.md
slug: rocketsloth-ai
tags:
- Advertising
- Artificial Intelligence
- Monetization
- Platform
- Publishers
website: https://rocketsloth.ai/
---
