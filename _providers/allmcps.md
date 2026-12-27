---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: AllMCPs Agentic Access
  operation_count: 17
  slug: allmcps-agentic-access
  summary_line: 17 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The A2a API from AllMCPs — 1 operation(s) for a2a.
  name: AllMCPs A2a API
  slug: allmcps-a2a-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Acp API from AllMCPs — 1 operation(s) for acp.
  name: AllMCPs Acp API
  slug: allmcps-acp-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Ads API from AllMCPs — 1 operation(s) for ads.
  name: AllMCPs Ads API
  slug: allmcps-ads-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Agent API from AllMCPs — 4 operation(s) for agent.
  name: AllMCPs Agent API
  slug: allmcps-agent-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Badge API from AllMCPs — 1 operation(s) for badge.
  name: AllMCPs Badge API
  slug: allmcps-badge-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Boost API from AllMCPs — 3 operation(s) for boost.
  name: AllMCPs Boost API
  slug: allmcps-boost-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Categories API from AllMCPs — 1 operation(s) for categories.
  name: AllMCPs Categories API
  slug: allmcps-categories-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Health API from AllMCPs — 1 operation(s) for health.
  name: AllMCPs Health API
  slug: allmcps-health-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Mcp API from AllMCPs — 1 operation(s) for mcp.
  name: AllMCPs MCP API
  slug: allmcps-mcp-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Search API from AllMCPs — 1 operation(s) for search.
  name: AllMCPs Search API
  slug: allmcps-search-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Servers API from AllMCPs — 1 operation(s) for servers.
  name: AllMCPs Servers API
  slug: allmcps-servers-api
- baseURL: https://allmcps.com
  baseurl_source: declared
  description: The Submit API from AllMCPs — 1 operation(s) for submit.
  name: AllMCPs Submit API
  slug: allmcps-submit-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/allmcps/capabilities/allmcps-capability-edges.yml
  title: AllMCPs Business Capability Map
  type: CapabilityMap
  url: capabilities/allmcps-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/allmcps/agentic-access/allmcps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allmcps-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/allmcps/plans/allmcps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allmcps-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allmcps/rules/allmcps-rules.yml
  title: ''
  type: Spectral
  url: rules/allmcps-rules.yml
- group: design
  href: https://artifacts.apis.io/allmcps/json-ld/allmcps-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allmcps-context.jsonld
- group: design
  href: https://artifacts.apis.io/allmcps/vocabulary/allmcps-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allmcps-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/allmcps/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/allmcps/data-model/allmcps-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allmcps-data-model.yml
- group: build
  href: https://artifacts.apis.io/allmcps/cli/allmcps-cli.yml
  title: ''
  type: CLI
  url: cli/allmcps-cli.yml
- group: auth
  href: https://artifacts.apis.io/allmcps/authentication/allmcps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allmcps-authentication.yml
- group: design
  href: https://artifacts.apis.io/allmcps/errors/allmcps-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allmcps-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allmcps/conformance/allmcps-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allmcps-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allmcps/llms/allmcps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allmcps-llms.txt
- group: other
  href: https://artifacts.apis.io/allmcps/a2a/allmcps-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allmcps-a2a.yml
- group: agent
  href: https://artifacts.apis.io/allmcps/mcp/allmcps-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/allmcps-mcp.yml
- group: auth
  href: https://artifacts.apis.io/allmcps/well-known/allmcps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allmcps-security.txt
- group: agent
  href: https://artifacts.apis.io/allmcps/well-known/allmcps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allmcps-well-known.yml
- group: other
  href: https://artifacts.apis.io/allmcps/hosts/allmcps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allmcps-hosts.yml
- group: other
  href: https://artifacts.apis.io/allmcps/vendors/allmcps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allmcps-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://allmcps.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allmcps.com/terms
- group: auth
  title: ''
  type: Security
  url: https://allmcps.com/best/security
- group: start
  title: ''
  type: Sandbox
  url: https://allmcps.com/tools/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allmcps.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://allmcps.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://allmcps.com/tags/news
- group: company
  title: ''
  type: Blog
  url: https://allmcps.com/blog
- group: auth
  href: https://artifacts.apis.io/allmcps/scopes/allmcps-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/allmcps-scopes.yml
- group: auth
  href: https://artifacts.apis.io/allmcps/security/allmcps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/allmcps-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/allmcps/security/allmcps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allmcps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allmcps.com
- group: docs
  title: ''
  type: Documentation
  url: https://allmcps.com/docs/api
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://allmcps.com/.well-known/agent-skills/index.json
created: '2026-11-11'
description: AllMCPs provides a definitive directory for discovering and installing Model Context Protocol (MCP) servers. Users can browse, search, and filter thousands of MCP server listings to find suitable integrations for AI agents like Claude and Cursor. The platform offers tools, documentation, and a searchable API to integrate MCP data into applications, enhancing AI capabilities across various use cases.
image: https://allmcps.com/opengraph-image
jsonld:
- class_count: 1
  name: Allmcps Context
  property_count: 5
  slug: allmcps-context
layout: provider
mcp_servers:
- description: Remote MCP server at allmcps.com.
  name: AllMCPs MCP Server
  slug: allmcps-mcp-yml
modified: '2026-11-11'
name: AllMCPs
nav: Providers
network: true
overview: 'AllMCPs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including A2a API, Acp API, Ads API, and 9 more. Tagged areas include Directory, MCP, AI Agents, Developer Tools, and Search & Data Extraction.


  The AllMCPs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AllMCPs'' developer surface includes CLI, authentication, sandbox, pricing, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: AllMCPs Plans Pricing
  plan_count: 5
  slug: allmcps-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: AllMCPs API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: allmcps-rules
scopes:
- name: AllMCPs Scopes
  scope_count: 2
  slug: allmcps-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.49
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 56.5
    developer_ergonomics: 41.3
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allmcps/allmcps-2026-12-08T191958.png
security:
- kind: authentication
  name: AllMCPs Authentication
  slug: allmcps-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AllMCPs Domain Security
  slug: allmcps-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AllMCPs Vulnerability Disclosure
  slug: allmcps-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: allmcps-claim-untagged-listing
  slug: allmcps-claim-untagged-listing
  url: https://artifacts.apis.io/allmcps/skills/allmcps-claim-untagged-listing.md
slug: allmcps
tags:
- Directory
- MCP
- AI Agents
- Developer Tools
- Search & Data Extraction
- Finance & Fintech
- Communications
- Knowledge & Memory
website: https://allmcps.com
---
