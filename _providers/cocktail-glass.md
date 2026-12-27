---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Free, keyless, read-only remote MCP server (stateless Streamable HTTP) exposing seven tools to search the 500-recipe catalogue, fetch full recipes, find drinks by ingredient or by film/TV appearance, '
  name: Cocktail Glass MCP Server
  slug: cocktail-glass-mcp-server
- description: The full 500-cocktail catalogue published as a static JSON download at https://cocktail.glass/cocktails.json, described in the api-catalog by a Schema.org structured-data graph at https://cocktail.gla
  name: Cocktail Glass Catalogue JSON
  slug: cocktail-glass-catalogue-json
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/cocktail-glass/plans/cocktail-glass-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cocktail-glass-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cocktail-glass/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cocktail-glass/conventions/cocktail-glass-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cocktail-glass-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cocktail-glass/security/cocktail-glass-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cocktail-glass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cocktail-glass/authentication/cocktail-glass-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cocktail-glass-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cocktail-glass/lifecycle/cocktail-glass-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cocktail-glass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cocktail-glass/lifecycle/cocktail-glass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cocktail-glass-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cocktail-glass/conformance/cocktail-glass-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cocktail-glass-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cocktail-glass/llms/cocktail-glass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cocktail-glass-llms.txt
- group: agent
  href: https://artifacts.apis.io/cocktail-glass/mcp/cocktail-glass-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cocktail-glass-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cocktail-glass/well-known/cocktail-glass-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cocktail-glass-security.txt
- group: agent
  href: https://artifacts.apis.io/cocktail-glass/well-known/cocktail-glass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cocktail-glass-well-known.yml
- group: other
  href: https://artifacts.apis.io/cocktail-glass/hosts/cocktail-glass-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocktail-glass-hosts.yml
- group: other
  href: https://artifacts.apis.io/cocktail-glass/vendors/cocktail-glass-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cocktail-glass-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cocktail-glass/security/cocktail-glass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cocktail-glass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cocktail-glass/security/cocktail-glass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocktail-glass-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocktail.glass/
- group: docs
  title: ''
  type: Documentation
  url: https://cocktail.glass/for-agents/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocktail.glass/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cocktail.glass/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/cocktail-glass/terms/cocktail-glass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cocktail-glass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cocktail-glass/privacy/cocktail-glass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cocktail-glass-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cocktail-glass/eligibility/cocktail-glass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cocktail-glass-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cocktail-glass/ai-preferences/cocktail-glass-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cocktail-glass-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cocktail-glass/data-license/cocktail-glass-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cocktail-glass-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cocktail.glass/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Cocktail Glass (cocktail.glass, styled Cocktail.glass) is a free cocktail recipe site with 500 recipes browsable by ingredient, glass and category, built to be read by people and AI agents alike. It runs a remote, stateless Streamable HTTP Model Context Protocol (MCP) server at https://cocktail.glass/mcp exposing seven read-only tools (search, list, full recipe, by ingredient, by film/TV appearance, makeable from your bar, random) plus a guided prompt, and also publishes the full catalogue as JSON (/cocktails.json), an llms.txt map, Markdown content negotiation, WebMCP, an RFC 9727 api-catalog and an MCP server card. No API key, no sign-up and no rate limits, per its For AI agents page.
image: https://cocktail.glass/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at cocktail.glass over streamable HTTP; 7 tools listed.
  name: Cocktail Glass MCP Server
  slug: cocktail-glass
modified: '2026-11-04'
name: Cocktail Glass
nav: Providers
network: true
overview: 'Cocktail Glass is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cocktails, Recipes, Food and Beverage, and MCP.


  Cocktail Glass'' developer surface includes authentication, documentation, and 24 more developer resources.'
plans:
- name: Cocktail Glass Plans Pricing
  plan_count: 1
  slug: cocktail-glass-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Cocktail Glass Rate Limits
  slug: cocktail-glass-rate-limits
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.86
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cocktail Glass Authentication
  slug: cocktail-glass-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cocktail Glass Domain Security
  slug: cocktail-glass-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Cocktail Glass Vulnerability Disclosure
  slug: cocktail-glass-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: cocktails-from-my-bar
  slug: cocktail-glass-cocktails-from-my-bar
  url: https://artifacts.apis.io/cocktail-glass/skills/cocktail-glass-cocktails-from-my-bar.md
- name: substitute-an-ingredient
  slug: cocktail-glass-substitute-an-ingredient
  url: https://artifacts.apis.io/cocktail-glass/skills/cocktail-glass-substitute-an-ingredient.md
slug: cocktail-glass
tags:
- Company
- Cocktails
- Recipes
- Food and Beverage
- MCP
- AI Agents
- Open Data
website: https://cocktail.glass/
---
