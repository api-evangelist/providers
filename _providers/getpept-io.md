---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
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
    markdown_negotiation: true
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: getpept Agentic Access
  operation_count: 24
  slug: getpept-io-agentic-access
  summary_line: 24 operations · 2 acting
api_count: 1
apis:
- description: Public, stateless Streamable HTTP Model Context Protocol server (io.getpept/clinics) with read-only tools, getpept:// resources and prompts for finding, price-checking, comparing and citing U.S. pepti
  name: getpept MCP Server
  slug: getpept-mcp-server
- description: Agent2Agent (A2A protocol 0.3.0) endpoint answering clinic search, price, comparison, coverage, peptide, regulatory and telehealth questions over the getpept index. No authentication; the agent card i
  name: getpept A2A Agent
  slug: getpept-a2a-agent
- baseURL: https://getpept.io
  baseurl_source: declared
  description: Stateless search, A2A, and health endpoints for AI agents.
  name: getpept Agents API
  slug: getpept-io-agents-api
- baseURL: https://getpept.io
  baseurl_source: declared
  description: The dataset as JSON and CSV.
  name: getpept Data API
  slug: getpept-io-data-api
- baseURL: https://getpept.io
  baseurl_source: declared
  description: Site guides for language models and change feeds.
  name: getpept Guides API
  slug: getpept-io-guides-api
- baseURL: https://getpept.io
  baseurl_source: declared
  description: Pages as Markdown.
  name: getpept Markdown API
  slug: getpept-io-markdown-api
- baseURL: https://getpept.io
  baseurl_source: declared
  description: Model Context Protocol server.
  name: getpept MCP API
  slug: getpept-io-mcp-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/getpept-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/getpept-io/agentic-access/getpept-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getpept-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/rules/getpept-io-rules.yml
  title: ''
  type: Spectral
  url: rules/getpept-io-rules.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/vocabulary/getpept-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getpept-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/getpept-io/changelog/getpept-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getpept-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/conventions/getpept-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getpept-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getpept-io/security/getpept-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getpept-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/lifecycle/getpept-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getpept-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/errors/getpept-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getpept-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getpept-io/conformance/getpept-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getpept-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getpept-io/llms/getpept-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getpept-io-llms.txt
- group: other
  href: https://artifacts.apis.io/getpept-io/a2a/getpept-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getpept-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/getpept-io/mcp/getpept-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getpept-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getpept-io/mcp/getpept-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getpept-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getpept-io/well-known/getpept-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getpept-io-security.txt
- group: agent
  href: https://artifacts.apis.io/getpept-io/well-known/getpept-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getpept-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getpept-io/hosts/getpept-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getpept-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/getpept-io/vendors/getpept-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getpept-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getpept-io/security/getpept-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getpept-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getpept-io/security/getpept-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpept-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getpept.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getpept.io/for-agents/
- group: docs
  title: ''
  type: Documentation
  url: https://getpept.io/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getpept.io/changelog/
- group: company
  title: ''
  type: Newsroom
  url: https://getpept.io/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getpept.io/privacy/
- group: company
  title: ''
  type: BlogFeed
  url: https://getpept.io/feed.xml
- group: other
  title: ''
  type: APICatalog
  url: https://getpept.io/.well-known/api-catalog
- group: other
  title: ''
  type: Licensing
  url: https://getpept.io/data/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ckwokli/getpept-mcp
- group: company
  title: ''
  type: About
  url: https://getpept.io/about/
- group: operate
  title: ''
  type: Support
  url: mailto:hello@getpept.io
created: '2026-12-25'
description: 'getpept is an independent, source-checked index of U.S. peptide therapy clinics published by Peptimonium, LLC, a Delaware company. It ranks clinics neutrally by public reviews, the clinical oversight named on their own websites and price transparency, and records clinic-published prices, named peptides and GLP-1 medications, confirmed active state board licenses and NPI records, each with its source URL and check date. Everything is public and read-only for agents: an open JSON/CSV dataset, a keyless REST search endpoint, Markdown twins of every page, a remote MCP server (io.getpept/clinics) and an A2A endpoint. getpept sells no peptides, gives no medical advice, and is unrelated to getpept.com or getpept.shop.'
image: https://getpept.io/assets/og.png?v=6
layout: provider
mcp_servers:
- description: Remote MCP server at getpept.io over streamable HTTP; 8 tools listed.
  name: getpept MCP Server
  slug: io-getpept-clinics
- description: ''
  name: getpept MCP Server
  slug: server-card-json
modified: '2026-12-25'
name: getpept
nav: Providers
network: true
overview: 'getpept publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Data API, Guides API, and 4 more. Tagged areas include Healthcare, Peptide Therapy, Clinics, Directory, and Open Data.


  The getpept catalog on APIs.io includes 1 Spectral governance ruleset.


  getpept''s developer surface includes changelog, documentation, support, and 29 more developer resources.'
plans:
- name: getpept Plans Pricing
  plan_count: 0
  slug: getpept-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: getpept Rate Limits
  slug: getpept-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: getpept API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: getpept-io-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 25.0
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: getpept Domain Security
  slug: getpept-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: getpept Vulnerability Disclosure
  slug: getpept-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: getpept-find-and-compare-clinics
  slug: getpept-io-find-and-compare-clinics
  url: https://artifacts.apis.io/getpept-io/skills/getpept-io-find-and-compare-clinics.md
- name: getpept-peptide-clinics
  slug: getpept-io-getpept-peptide-clinics
  url: https://artifacts.apis.io/getpept-io/skills/getpept-io-getpept-peptide-clinics.md
slug: getpept-io
tags:
- Healthcare
- Peptide Therapy
- Clinics
- Directory
- Open Data
- Search
- MCP
- A2A
- Pricing Transparency
website: https://getpept.io/
---
