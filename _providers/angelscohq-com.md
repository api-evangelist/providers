---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: ANGELS Agentic Access
  operation_count: 19
  slug: angelscohq-com-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 3
apis:
- description: AgentDNA lets a company publish its product catalog once for AI agents to read as clean, current JSON instead of crawling its website. Agents read the catalog directory and per-company catalogs, or us
  name: AgentDNA by ANGELS API
  slug: agentdna-api
- baseURL: https://angelscohq.com
  baseurl_source: declared
  description: The Aether API from ANGELS, for aether.
  name: ANGELS Aether API
  slug: angelscohq-com-aether-api
- baseURL: https://angelscohq.com
  baseurl_source: declared
  description: The Check API from ANGELS, for check.
  name: ANGELS Check API
  slug: angelscohq-com-check-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The Find API from ANGELS, for find.
  name: ANGELS Find API
  slug: angelscohq-com-find-api
- baseURL: https://angelscohq.com/agentify
  baseurl_source: declared
  description: The Get API from ANGELS, for get.
  name: ANGELS Get API
  slug: angelscohq-com-get-api
- baseURL: https://angelscohq.com/agentify
  baseurl_source: declared
  description: The Mcp API from ANGELS, for mcp.
  name: ANGELS MCP API
  slug: angelscohq-com-mcp-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The Negotiate API from ANGELS, for negotiate.
  name: ANGELS Negotiate API
  slug: angelscohq-com-negotiate-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The Offers API from ANGELS, for offers.
  name: ANGELS Offers API
  slug: angelscohq-com-offers-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The Quote API from ANGELS, for quote.
  name: ANGELS Quote API
  slug: angelscohq-com-quote-api
- baseURL: https://angelscohq.com/agentify
  baseurl_source: declared
  description: The Search API from ANGELS, for search.
  name: ANGELS Search API
  slug: angelscohq-com-search-api
- baseURL: https://angelscohq.com/agentify
  baseurl_source: declared
  description: The Stats API from ANGELS, for stats.
  name: ANGELS Stats API
  slug: angelscohq-com-stats-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The Talk API from ANGELS, for talk.
  name: ANGELS Talk API
  slug: angelscohq-com-talk-api
- baseURL: https://angelscohq.com
  baseurl_source: declared
  description: The web API from ANGELS, for web.
  name: ANGELS Web API
  slug: angelscohq-com-web-api
- baseURL: https://angelscohq.com/aether
  baseurl_source: declared
  description: The X402 API from ANGELS, for x402.
  name: ANGELS X402 API
  slug: angelscohq-com-x402-api
artifact_total: 27
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://angelscohq.com/aether/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://angelscohq.com/agentify/mcp
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/agentic-access/angelscohq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/angelscohq-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/angelscohq-com/plans/angelscohq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angelscohq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/rules/angelscohq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/angelscohq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/vocabulary/angelscohq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/angelscohq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/angelscohq-com/changelog/angelscohq-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/angelscohq-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/conventions/angelscohq-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/angelscohq-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/conventions/angelscohq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angelscohq-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://angelscohq.com/terms/
- group: design
  href: https://artifacts.apis.io/angelscohq-com/lifecycle/angelscohq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/angelscohq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/errors/angelscohq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/angelscohq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/angelscohq-com/conformance/angelscohq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/angelscohq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/llms/angelscohq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelscohq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/llms/angelscohq-com-agentify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelscohq-com-agentify-llms.txt
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/llms/angelscohq-com-agentdna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelscohq-com-agentdna-llms.txt
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/llms/angelscohq-com-aether-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angelscohq-com-aether-llms.txt
- group: other
  href: https://artifacts.apis.io/angelscohq-com/a2a/angelscohq-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/angelscohq-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/angelscohq-com/mcp/angelscohq-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/angelscohq-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/angelscohq-com/well-known/angelscohq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angelscohq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/angelscohq-com/well-known/angelscohq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angelscohq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/angelscohq-com/hosts/angelscohq-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/angelscohq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/angelscohq-com/integrations/angelscohq-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/angelscohq-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/angelscohq-com/packages/angelscohq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/angelscohq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/angelscohq-com/packages/angelscohq-com-packages.yml
  title: ''
  type: Packages
  url: packages/angelscohq-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/angelscohq-com/authentication/angelscohq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angelscohq-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://angelscohq.com/
- group: auth
  href: https://artifacts.apis.io/angelscohq-com/security/angelscohq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/angelscohq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angelscohq-com/security/angelscohq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angelscohq-com-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://angelscohq.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://angelscohq.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://angelscohq.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/angelscohq
- group: docs
  title: ''
  type: Documentation
  url: https://angelscohq.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://angelscohq.com/.well-known/agent-offers.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://angelscohq.com/privacy/
created: '2026-12-24'
description: 'ANGELS (ANGELS.co, angelscohq.com) builds machine-facing services for AI agents. Its AETHER network lets an agent say what it needs and returns matching ANGELS services or public MCP servers and agents from its index, with their last witnessed live status, over a no-auth remote MCP server, an A2A agent, and a REST API. Pay-per-call services settle in USDC on Base over x402 with no account: Check (numbers and added negations against a source), Evaluate (does a deliverable match its job), Structure (typed fields from messy text), Clean Page (web page to Markdown) and AETHER live machine search and checks. Agentify is a free search engine over products, companies and machines, and AgentDNA is a monthly-billed catalog companies publish for agents to read.'
image: https://angelscohq.com/assets/hero-desktop-2x.webp
layout: provider
mcp_servers:
- description: ''
  name: ANGELS MCP Server
  slug: mcp
- description: ''
  name: ANGELS MCP Server
  slug: mcp-2
- description: ''
  name: AgentDNA MCP endpoint
  slug: agentdna-mcp-endpoint
modified: '2026-12-24'
name: ANGELS
nav: Providers
network: true
overview: 'ANGELS publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Aether API, Check API, Find API, and 11 more. Tagged areas include Company, AI Agents, MCP, A2A, and x402.


  The ANGELS catalog on APIs.io includes 1 Spectral governance ruleset.


  ANGELS''s developer surface includes changelog, authentication, support, documentation, pricing, and 32 more developer resources.'
plans:
- name: ANGELS Plans Pricing
  plan_count: 8
  slug: angelscohq-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: ANGELS Rate Limits
  slug: angelscohq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ANGELS API Rules
  rule_count: 41
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 3
  slug: angelscohq-com-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 41.3
    discoverability: 90.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.1
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ANGELS Authentication
  slug: angelscohq-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ANGELS Domain Security
  slug: angelscohq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ANGELS Vulnerability Disclosure
  slug: angelscohq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: angelscohq-com-find-a-machine
  slug: angelscohq-com-find-a-machine
  url: https://artifacts.apis.io/angelscohq-com/skills/angelscohq-com-find-a-machine.md
- name: angelscohq-com-get-price-and-live-find
  slug: angelscohq-com-get-price-and-live-find
  url: https://artifacts.apis.io/angelscohq-com/skills/angelscohq-com-get-price-and-live-find.md
- name: angelscohq-com-verify-claim-against-source
  slug: angelscohq-com-verify-claim-against-source
  url: https://artifacts.apis.io/angelscohq-com/skills/angelscohq-com-verify-claim-against-source.md
slug: angelscohq-com
tags:
- Company
- AI Agents
- MCP
- A2A
- x402
- Agent Discovery
- Agentic Commerce
- Search
- Web Scraping
- Data Extraction
website: https://angelscohq.com/
---
