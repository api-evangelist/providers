---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: API Change Feed Agentic Access
  operation_count: 16
  slug: changefeed-dev-agentic-access
  summary_line: 16 operations
api_count: 3
apis:
- baseURL: https://protocols.changefeed.dev
  baseurl_source: declared
  description: The Contract Check API from API Change Feed, for contract check.
  name: API Change Feed Contract Check API
  slug: changefeed-dev-contract-check-api
- baseURL: https://tx.changefeed.dev
  baseurl_source: declared
  description: The Explain API from API Change Feed, for explain.
  name: API Change Feed Explain API
  slug: changefeed-dev-explain-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Preview API from API Change Feed, for preview.
  name: API Change Feed Preview API
  slug: changefeed-dev-preview-api
- baseURL: https://protocols.changefeed.dev
  baseurl_source: declared
  description: The Protocols API from API Change Feed, for protocols.
  name: API Change Feed Protocols API
  slug: changefeed-dev-protocols-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Safety Audit API from API Change Feed, for safety audit.
  name: API Change Feed Safety Audit API
  slug: changefeed-dev-safety-audit-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Safety Check API from API Change Feed, for safety check.
  name: API Change Feed Safety Check API
  slug: changefeed-dev-safety-check-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Safety Quick API from API Change Feed, for safety quick.
  name: API Change Feed Safety Quick API
  slug: changefeed-dev-safety-quick-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Sources API from API Change Feed, for sources.
  name: API Change Feed Sources API
  slug: changefeed-dev-sources-api
- baseURL: https://tx.changefeed.dev
  baseurl_source: declared
  description: The Tx Status API from API Change Feed, for tx status.
  name: API Change Feed Tx Status API
  slug: changefeed-dev-tx-status-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Upgrade Check API from API Change Feed, for upgrade check.
  name: API Change Feed Upgrade Check API
  slug: changefeed-dev-upgrade-check-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Changes API from API Change Feed, for changes.
  name: API Change Feed Changes API
  slug: changefeed-dev-changes-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Digest API from API Change Feed, for digest.
  name: API Change Feed Digest API
  slug: changefeed-dev-digest-api
- baseURL: https://changefeed.dev
  baseurl_source: declared
  description: The Quick Check API from API Change Feed, for quick check.
  name: API Change Feed Quick Check API
  slug: changefeed-dev-quick-check-api
artifact_total: 27
common:
- group: agent
  title: ''
  type: MCPServer
  url: https://changefeed.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://protocols.changefeed.dev/mcp
- group: agent
  title: ''
  type: MCPServer
  url: https://tx.changefeed.dev/mcp
- group: agent
  href: https://artifacts.apis.io/changefeed-dev/agentic-access/changefeed-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/changefeed-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/changefeed-dev/rate-limits/changefeed-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/changefeed-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/changefeed-dev/plans/changefeed-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/changefeed-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/changefeed-dev/rules/changefeed-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/changefeed-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/changefeed-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/changefeed-dev/conventions/changefeed-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/changefeed-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/changefeed-dev/sandbox/changefeed-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/changefeed-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/changefeed-dev/authentication/changefeed-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/changefeed-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/changefeed-dev/lifecycle/changefeed-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/changefeed-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/changefeed-dev/errors/changefeed-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/changefeed-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/changefeed-dev/conformance/changefeed-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/changefeed-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/changefeed-dev/llms/changefeed-dev-tx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changefeed-dev-tx-llms.txt
- group: agent
  href: https://artifacts.apis.io/changefeed-dev/llms/changefeed-dev-protocols-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changefeed-dev-protocols-llms.txt
- group: agent
  href: https://artifacts.apis.io/changefeed-dev/llms/changefeed-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changefeed-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/changefeed-dev/mcp/changefeed-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/changefeed-dev-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/changefeed-dev/hosts/changefeed-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/changefeed-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/changefeed-dev/integrations/changefeed-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/changefeed-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/changefeed-dev/vendors/changefeed-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/changefeed-dev-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://changefeed.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://changefeed.dev/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://changefeed.dev/#plan
- group: start
  title: ''
  type: SignUp
  url: https://changefeed.dev/billing/free
- group: start
  title: Manage your plan
  type: Login
  url: https://changefeed.dev/billing/manage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://changefeed.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://changefeed.dev/privacy
- group: auth
  href: https://artifacts.apis.io/changefeed-dev/security/changefeed-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changefeed-dev-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://changefeed.dev/privacy
created: '2026-12-24'
description: API Change Feed (changefeed.dev) publishes machine-readable breaking changes, deprecations and security fixes for popular APIs and SDKs, read straight from release notes, so AI coding agents whose training data is out of date can check what changed since the version they know before writing code. It also checks whether an exact npm or PyPI package version has known vulnerabilities (OSV.dev), is deprecated or yanked. Sibling services from the same operator cover DeFi protocol governance and contract-control changes (Protocol Change Feed) and plain-language Ethereum/Base transaction explanations (Transaction Explainer). Free quick checks; paid routes are charged per call over x402 in USDC on Base with no account, or through a $12/month card plan with an API key. Every surface is exposed as a REST API and a remote MCP server.
image: https://changefeed.dev/favicon.svg
layout: provider
mcp_servers:
- description: ''
  name: API Change Feed MCP Server
  slug: mcp
- description: ''
  name: API Change Feed MCP Server
  slug: mcp-2
- description: ''
  name: API Change Feed MCP Server
  slug: mcp-3
modified: '2026-12-24'
name: API Change Feed
nav: Providers
network: true
overview: 'API Change Feed publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Contract Check API, Explain API, Preview API, and 10 more. Tagged areas include Company, Change Management, Breaking Changes, Deprecation, and Software Supply Chain.


  The API Change Feed catalog on APIs.io includes 1 Spectral governance ruleset.


  API Change Feed''s developer surface includes sandbox, authentication, documentation, pricing, signup flow, and 25 more developer resources.'
plans:
- name: API Change Feed Plans Pricing
  plan_count: 8
  slug: changefeed-dev-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: API Change Feed Rate Limits
  slug: changefeed-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: API Change Feed API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: changefeed-dev-rules
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 47.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.79
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 56.2
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: API Change Feed Authentication
  slug: changefeed-dev-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: API Change Feed Domain Security
  slug: changefeed-dev-domain-security
  summary_line: TLSv1.3
skill_count: 5
skills:
- name: audit-dependency-safety
  slug: changefeed-dev-audit-dependency-safety
  url: https://artifacts.apis.io/changefeed-dev/skills/changefeed-dev-audit-dependency-safety.md
- name: check-defi-protocol
  slug: changefeed-dev-check-defi-protocol
  url: https://artifacts.apis.io/changefeed-dev/skills/changefeed-dev-check-defi-protocol.md
- name: check-library-changes
  slug: changefeed-dev-check-library-changes
  url: https://artifacts.apis.io/changefeed-dev/skills/changefeed-dev-check-library-changes.md
- name: explain-transaction
  slug: changefeed-dev-explain-transaction
  url: https://artifacts.apis.io/changefeed-dev/skills/changefeed-dev-explain-transaction.md
- name: track-library-changes
  slug: changefeed-dev-track-library-changes
  url: https://artifacts.apis.io/changefeed-dev/skills/changefeed-dev-track-library-changes.md
slug: changefeed-dev
tags:
- Company
- Change Management
- Breaking Changes
- Deprecation
- Software Supply Chain
- Security
- AI Agents
- MCP
- x402
- Developer Tools
- Blockchain
website: https://changefeed.dev/
---
