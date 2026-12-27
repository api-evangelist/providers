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
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Pipeworx Agentic Access
  operation_count: 7
  slug: pipeworx-io-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://gateway.pipeworx.io
  baseurl_source: declared
  description: The Ask API from Pipeworx, for ask.
  name: Pipeworx Ask API
  slug: pipeworx-io-ask-api
- baseURL: https://gateway.pipeworx.io
  baseurl_source: declared
  description: The Facts API from Pipeworx, for facts.
  name: Pipeworx Facts API
  slug: pipeworx-io-facts-api
- baseURL: https://gateway.pipeworx.io
  baseurl_source: declared
  description: The Llms.txt API from Pipeworx, for llms.txt.
  name: Pipeworx Llms.txt API
  slug: pipeworx-io-llms-txt-api
- baseURL: https://gateway.pipeworx.io
  baseurl_source: declared
  description: The Tools API from Pipeworx, for tools.
  name: Pipeworx Tools API
  slug: pipeworx-io-tools-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/pipeworx-io/agentic-access/pipeworx-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipeworx-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pipeworx-io/plans/pipeworx-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipeworx-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pipeworx-io/rules/pipeworx-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeworx-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/pipeworx-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/pipeworx-io/cli/pipeworx-io-cli.yml
  title: ''
  type: CLI
  url: cli/pipeworx-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/pipeworx-io/security/pipeworx-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pipeworx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeworx-io/authentication/pipeworx-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipeworx-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pipeworx-io/errors/pipeworx-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipeworx-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipeworx-io/conformance/pipeworx-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipeworx-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipeworx-io/llms/pipeworx-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipeworx-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pipeworx-io/a2a/pipeworx-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pipeworx-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/pipeworx-io/mcp/pipeworx-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipeworx-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pipeworx-io/well-known/pipeworx-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pipeworx-io-security.txt
- group: agent
  href: https://artifacts.apis.io/pipeworx-io/well-known/pipeworx-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipeworx-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipeworx-io/hosts/pipeworx-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipeworx-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipeworx-io/vendors/pipeworx-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pipeworx-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipeworx.io/terms
- group: operate
  title: ''
  type: Support
  url: https://pipeworx.io/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://pipeworx.io/status
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@pipeworx/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipeworx.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pipeworx.io/explore/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pipeworx-io
- group: company
  title: ''
  type: Blog
  url: https://pipeworx.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pipeworx.io/docs/getting-started/ai-agents
- group: docs
  title: ''
  type: APIReference
  url: https://pipeworx.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/pipeworx-io/security/pipeworx-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pipeworx-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pipeworx-io/security/pipeworx-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipeworx-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipeworx.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pipeworx.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pipeworx.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pipeworx.io/signup?via=nav
created: '2026-12-24'
description: Pipeworx provides a live data platform for AI agents, aggregating over 6,300 primary sources such as SEC filings, FDA approvals, Federal Reserve data, clinical trials, USPTO patents, and EPA records. The service offers real-time, cited answers with source links, enabling agents to retrieve up-to-date information across finance, healthcare, regulatory, and market domains without needing API keys. Users can explore packs, verticals, and integrate the data via documented endpoints for production workflows.
image: https://pipeworx.io/og-image.png?v=copper
layout: provider
mcp_servers:
- description: Remote MCP server at gateway.pipeworx.io.
  name: Pipeworx MCP Server
  slug: pipeworx-io-mcp-yml
modified: '2026-12-24'
name: Pipeworx
nav: Providers
network: true
overview: 'Pipeworx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Ask API, Facts API, Llms.txt API, and 1 more. Tagged areas include Data, Artificial Intelligence, Platform, Real-Time, and Aggregation.


  The Pipeworx catalog on APIs.io includes 1 Spectral governance ruleset.


  Pipeworx''s developer surface includes CLI, authentication, support, engineering blog, getting-started guide, API reference, documentation, and 25 more developer resources.'
plans:
- name: Pipeworx Plans Pricing
  plan_count: 3
  slug: pipeworx-io-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Pipeworx API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: pipeworx-io-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 47.3
    developer_ergonomics: 64.5
    discoverability: 86.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipeworx Authentication
  slug: pipeworx-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pipeworx Domain Security
  slug: pipeworx-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pipeworx Vulnerability Disclosure
  slug: pipeworx-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pipeworx-io-use-tool
  slug: pipeworx-io-use-tool
  url: https://artifacts.apis.io/pipeworx-io/skills/pipeworx-io-use-tool.md
slug: pipeworx-io
tags:
- Data
- Artificial Intelligence
- Platform
- Real-Time
- Aggregation
website: https://pipeworx.io/
---
