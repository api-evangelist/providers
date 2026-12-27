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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Investboard Agentic Access
  operation_count: 73
  slug: investboard-com-agentic-access
  summary_line: 73 operations · 18 acting
api_count: 2
apis:
- description: First-party hosted Streamable HTTP MCP server registered as com.investboard/investboard. Discovery (initialize, tools/list) works without sign-in; holdings analysis, backtest and stress-test tools acc
  name: Investboard MCP Server
  slug: mcp-server
- baseURL: https://investboard.com/api/v1/public/calculators
  baseurl_source: declared
  description: Public, keyless REST API for Investboard's personal-finance and German investment-tax calculators (Abgeltungssteuer, Vorabpauschale, ETF savings plans, FIRE, withdrawal plans, rebalancing and more). E
  name: Investboard Public Calculator API
  slug: calculators-api
- baseURL: https://investboard.com/api/v1/public/portfolio-analysis
  baseurl_source: declared
  description: 'Public, keyless REST API that analyses caller-supplied holdings without an account: allocation, ETF overlap and look-through, concentration, sector, geography, currency and industry exposure, costs an'
  name: Investboard Public Portfolio Analysis API
  slug: portfolio-analysis-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/investboard-com/capabilities/investboard-com-capability-edges.yml
  title: Investboard Business Capability Map
  type: CapabilityMap
  url: capabilities/investboard-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/investboard-com/conventions/investboard-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/investboard-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/investboard-com/authentication/investboard-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/investboard-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/investboard-com/agentic-access/investboard-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/investboard-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/investboard-com/rules/investboard-com-rules.yml
  title: ''
  type: Spectral
  url: rules/investboard-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/investboard-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/investboard-com/errors/investboard-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/investboard-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/investboard-com/conformance/investboard-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/investboard-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/investboard-com/mcp/investboard-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/investboard-com-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/investboard-com/integrations/investboard-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/investboard-com-integration-edges.yml
- group: other
  title: ''
  type: Leadership
  url: https://investboard.com/team/david-portrait.jpg
- group: start
  title: ''
  type: GettingStarted
  url: https://investboard.com/api/v1/public/calculators/guide
- group: commercial
  href: https://artifacts.apis.io/investboard-com/plans/investboard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/investboard-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/investboard-com/llms/investboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investboard-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investboard-com-security.txt
- group: auth
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investboard-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/investboard-com/well-known/investboard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investboard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/investboard-com/hosts/investboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/investboard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/investboard-com/vendors/investboard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/investboard-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://investboard.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://investboard.com/press
- group: start
  title: ''
  type: Login
  url: https://investboard.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/investboard
- group: company
  title: ''
  type: Blog
  url: https://investboard.com/de/wissen/blog
- group: auth
  href: https://artifacts.apis.io/investboard-com/security/investboard-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/investboard-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investboard-com/security/investboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://investboard.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://investboard.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://investboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://investboard.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://investboard.com/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://investboard.com/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://investboard.com/calculators/api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/investboard/ai-toolkit
created: '2026-11-12'
description: Investboard provides AI‑enhanced portfolio analysis and reporting tools for self‑directed investors. The platform offers read‑only portfolio data ingestion, AI‑driven insights, customizable portfolio building, and a suite of products including a premium subscription, AI toolkit, and open‑source resources. It runs on AWS in Frankfurt with Supabase for data storage, emphasizing security and privacy. Developers and AI agents can use two public, keyless REST APIs with OpenAPI 3.1 contracts (personal-finance calculators and portfolio analysis of caller-supplied holdings) and a hosted MCP server, plus an AI Toolkit of agent skills.
image: https://investboard.com/opengraph-image-rakxaa?5c60889fbcd55509
layout: provider
mcp_servers:
- description: Remote MCP server at app.investboard.com over streamable HTTP requiring OAuth; 25 tools listed.
  name: Investboard MCP Server
  slug: investboard-mcp-server
modified: '2026-12-02'
name: Investboard
nav: Providers
network: true
overview: 'Investboard publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Public Calculator API, Public Portfolio Analysis API, and 1 more. Tagged areas include Company, Artificial Intelligence, Portfolio, Finance, and Investment.


  The Investboard catalog on APIs.io includes 1 Spectral governance ruleset.


  Investboard''s developer surface includes authentication, getting-started guide, engineering blog, documentation, pricing, changelog, API reference, and 28 more developer resources.'
plans:
- name: Investboard Plans Pricing
  plan_count: 3
  slug: investboard-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Investboard Rate Limits
  slug: investboard-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Investboard API Rules
  rule_count: 37
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 5
  slug: investboard-com-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.58
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 48.8
    discoverability: 95.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/investboard-com/investboard-com-2026-12-08T221049.png
security:
- kind: authentication
  name: Investboard Authentication
  slug: investboard-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Investboard Domain Security
  slug: investboard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Investboard Vulnerability Disclosure
  slug: investboard-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: investment-decision-making
  slug: investboard-com-investment-decision-making
  url: https://artifacts.apis.io/investboard-com/skills/investboard-com-investment-decision-making.md
- name: investment-strategy-check
  slug: investboard-com-investment-strategy-check
  url: https://artifacts.apis.io/investboard-com/skills/investboard-com-investment-strategy-check.md
- name: investment-thesis
  slug: investboard-com-investment-thesis
  url: https://artifacts.apis.io/investboard-com/skills/investboard-com-investment-thesis.md
- name: portfolio-analysis
  slug: investboard-com-portfolio-analysis-skill
  url: https://artifacts.apis.io/investboard-com/skills/investboard-com-portfolio-analysis-skill.md
- name: portfolio-intelligence
  slug: investboard-com-portfolio-intelligence
  url: https://artifacts.apis.io/investboard-com/skills/investboard-com-portfolio-intelligence.md
slug: investboard-com
tags:
- Company
- Artificial Intelligence
- Portfolio
- Finance
- Investment
website: https://investboard.com/
---
