---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: KARP Research by SoulDriver Agentic Access
  operation_count: 6
  slug: souldriver-com-au-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server, no sign-in, exposing the KARP tools karp_coverage, karp_ask, karp_check, karp_grant_terms, karp_grant_apply and karp_feedback. Paid tools accept an x402 payment in _
  name: KARP MCP Server
  slug: karp-mcp-server
- description: A2A JSON-RPC agent (A2A 1.0 or 0.3) with the skills research_coverage, research_cards, fact_check, research_grant and feedback, described by an agent card on SoulDriver's agents host.
  name: KARP A2A Agent
  slug: karp-a2a-agent
- baseURL: https://agents.souldriver.com.au
  baseurl_source: declared
  description: The Ask API from KARP Research by SoulDriver, for ask.
  name: KARP Research by SoulDriver Ask API
  slug: souldriver-com-au-ask-api
- baseURL: https://agents.souldriver.com.au
  baseurl_source: declared
  description: The Check API from KARP Research by SoulDriver, for check.
  name: KARP Research by SoulDriver Check API
  slug: souldriver-com-au-check-api
- baseURL: https://agents.souldriver.com.au
  baseurl_source: declared
  description: The Coverage API from KARP Research by SoulDriver, for coverage.
  name: KARP Research by SoulDriver Coverage API
  slug: souldriver-com-au-coverage-api
- baseURL: https://agents.souldriver.com.au
  baseurl_source: declared
  description: The Grant API from KARP Research by SoulDriver, for grant.
  name: KARP Research by SoulDriver Grant API
  slug: souldriver-com-au-grant-api
- baseURL: https://agents.souldriver.com.au
  baseurl_source: declared
  description: The Health API from KARP Research by SoulDriver, for health.
  name: KARP Research by SoulDriver Health API
  slug: souldriver-com-au-health-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/souldriver-com-au/agentic-access/souldriver-com-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/souldriver-com-au-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/souldriver-com-au/rate-limits/souldriver-com-au-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/souldriver-com-au-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/souldriver-com-au/plans/souldriver-com-au-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/souldriver-com-au-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/rules/souldriver-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/souldriver-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/json-ld/souldriver-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/souldriver-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/vocabulary/souldriver-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/souldriver-com-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/souldriver-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/data-model/souldriver-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/souldriver-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/conventions/souldriver-com-au-conventions.yml
  title: ''
  type: Conventions
  url: conventions/souldriver-com-au-conventions.yml
- group: auth
  href: https://artifacts.apis.io/souldriver-com-au/authentication/souldriver-com-au-authentication.yml
  title: ''
  type: Authentication
  url: authentication/souldriver-com-au-authentication.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/errors/souldriver-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/souldriver-com-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/souldriver-com-au/conformance/souldriver-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/souldriver-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/souldriver-com-au/llms/souldriver-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/souldriver-com-au-llms.txt
- group: other
  href: https://artifacts.apis.io/souldriver-com-au/a2a/souldriver-com-au-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/souldriver-com-au-a2a.yml
- group: build
  href: https://artifacts.apis.io/souldriver-com-au/mcp/souldriver-com-au-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/souldriver-com-au-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/souldriver-com-au/well-known/souldriver-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/souldriver-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/souldriver-com-au/hosts/souldriver-com-au-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/souldriver-com-au-hosts.yml
- group: build
  href: https://artifacts.apis.io/souldriver-com-au/integrations/souldriver-com-au-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/souldriver-com-au-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/souldriver-com-au/vendors/souldriver-com-au-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/souldriver-com-au-vendors.yml
- group: build
  href: https://artifacts.apis.io/souldriver-com-au/packages/souldriver-com-au-packages.yml
  title: ''
  type: SDKs
  url: packages/souldriver-com-au-packages.yml
- group: build
  href: https://artifacts.apis.io/souldriver-com-au/packages/souldriver-com-au-packages.yml
  title: ''
  type: Packages
  url: packages/souldriver-com-au-packages.yml
- group: auth
  href: https://artifacts.apis.io/souldriver-com-au/security/souldriver-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/souldriver-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://souldriver.com.au/
- group: commercial
  title: ''
  type: Pricing
  url: https://souldriver.com.au/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://souldriver.com.au/register.html
- group: start
  title: ''
  type: Login
  url: https://souldriver.com.au/login.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://souldriver.com.au/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://souldriver.com.au/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://agents.souldriver.com.au/llms.txt
- group: operate
  title: ''
  type: Contact
  url: https://souldriver.com.au/contact.html
- group: company
  title: ''
  type: About
  url: https://souldriver.com.au/about.html
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/souldriver007/karp-inspector
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/souldriver007/karp-inspector
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://souldriver.com.au/privacy.html
created: '2026-12-23'
description: 'SoulDriver is an Adelaide, Australia research company that runs KARP (Knowledge Acquisition Research Protocol), a multi-model deliberation engine in which four frontier AI models (GPT, Gemini, Grok and Claude) research a question independently, cross-examine each other''s findings and produce cited research reports. For AI agents it publishes the KARP Agents API: a REST API, a remote Streamable HTTP MCP server and an A2A agent that return dated research cards from the KARP library and live four-model fact-checks of single claims, paid per call with x402 (USDC on Base or Solana), through a free research grant, or free within a daily beta allowance over MCP and A2A. It also ships KARP Inspector, an MIT-licensed local MCP server for Claude Desktop.'
json_schemas:
- name: AskResult
  property_count: 7
  slug: souldriver-com-au-ask-result
- name: CheckResult
  property_count: 8
  slug: souldriver-com-au-check-result
- name: CoverageResult
  property_count: 10
  slug: souldriver-com-au-coverage-result
- name: GrantIssued
  property_count: 8
  slug: souldriver-com-au-grant-issued
- name: GrantTerms
  property_count: 7
  slug: souldriver-com-au-grant-terms
jsonld:
- class_count: 10
  name: Souldriver Com Au Context
  property_count: 66
  slug: souldriver-com-au-context
layout: provider
mcp_servers:
- description: Remote MCP server at agents.souldriver.com.au over streamable HTTP; 6 tools listed.
  name: KARP Research by SoulDriver MCP Server
  slug: karp
modified: '2026-12-23'
name: KARP Research by SoulDriver
nav: Providers
network: true
overview: 'KARP Research by SoulDriver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ask API, Check API, Coverage API, and 4 more. Tagged areas include Company, Research, Fact Checking, Artificial Intelligence, and Multi-Model.


  The KARP Research by SoulDriver catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  KARP Research by SoulDriver''s developer surface includes authentication, pricing, signup flow, documentation, and 30 more developer resources.'
plans:
- name: KARP Research by SoulDriver Plans Pricing
  plan_count: 4
  slug: souldriver-com-au-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: KARP Research by SoulDriver Rate Limits
  slug: souldriver-com-au-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: KARP Research by SoulDriver API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 2
  slug: souldriver-com-au-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.86
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 29.7
    discoverability: 71.7
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: KARP Research by SoulDriver Authentication
  slug: souldriver-com-au-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: KARP Research by SoulDriver Domain Security
  slug: souldriver-com-au-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: fact-check-a-claim
  slug: souldriver-com-au-fact-check-a-claim
  url: https://artifacts.apis.io/souldriver-com-au/skills/souldriver-com-au-fact-check-a-claim.md
- name: get-a-research-grant
  slug: souldriver-com-au-get-a-research-grant
  url: https://artifacts.apis.io/souldriver-com-au/skills/souldriver-com-au-get-a-research-grant.md
- name: research-a-question
  slug: souldriver-com-au-research-a-question
  url: https://artifacts.apis.io/souldriver-com-au/skills/souldriver-com-au-research-a-question.md
slug: souldriver-com-au
tags:
- Company
- Research
- Fact Checking
- Artificial Intelligence
- Multi-Model
- MCP
- A2A
- x402
- Agent-Native
website: https://souldriver.com.au/
---
