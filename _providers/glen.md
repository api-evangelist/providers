---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/glen/security/glen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryglen.com/
- group: company
  title: ''
  type: Blog
  url: https://tryglen.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://tryglen.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryglen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryglen.com/privacy
- group: agent
  href: https://artifacts.apis.io/glen/mcp/glen-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glen-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/glen/terms/glen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glen/privacy/glen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glen/eligibility/glen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glen/ai-preferences/glen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glen/data-license/glen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glen-data-license.yml
created: '2026-07-17'
description: Glen is a Y Combinator (Summer 2026) startup building a shared organizational learning and memory system for fleets of AI agents. The platform acts as a centralized store that every AI agent in a company can read from and write to, so that when one agent learns something the whole organization gains access to it. Glen preserves decisions, customer insights and operational procedures with full audit trails, applies role-based access control per observation at recall time, and connects to coding agents, PR assistants, bug bots and sales agents over the Model Context Protocol (MCP). It integrates with the tools where work already lives (code repositories, pull requests, issues, documentation and meetings) to give both agents and humans unified organizational context, aiming to eliminate knowledge silos, reduce new-hire ramp time and retain institutional knowledge through employee turnover. The company is pre-launch and operating a waitlist; its primary integration surface is an
  MCP server rather than a traditional REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glen.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: Glen MCP Server
  slug: glen
modified: '2026-07-19'
name: Glen
nav: Providers
network: true
overview: 'Glen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Organizational Memory.


  Glen''s developer surface includes engineering blog, signup flow, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glen/glen-2026-10-11T185349.png
security:
- kind: domain-security
  name: Glen Domain Security
  slug: glen-domain-security
  summary_line: TLSv1.3 · HSTS
slug: glen
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Organizational Memory
- Knowledge Management
- Developer Tools
- Y Combinator
website: https://tryglen.com/
---
