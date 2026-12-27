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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Pingoru Agentic Access
  operation_count: 10
  slug: pingoru-io-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- description: 'Streamable HTTP MCP servers: a public no-key server with provider status, component, incident, search and alert-signup tools, and a Pro server (Bearer API key) that adds tools for an account''s own mon'
  name: Pingoru MCP Server
  slug: pingoru-mcp-server
- description: A2A JSON-RPC agent (protocol 1.0) that answers whether a vendor is down, lists recent incidents and finds status pages; tasks complete synchronously with text and JSON parts. No account needed.
  name: Pingoru Status Agent (A2A)
  slug: pingoru-a2a-agent
- baseURL: https://pingoru.io
  baseurl_source: declared
  description: The Providers API from Pingoru, for providers.
  name: Pingoru Providers API
  slug: pingoru-io-providers-api
- baseURL: https://pingoru.io
  baseurl_source: declared
  description: The Providers Recent Incidents API from Pingoru, for providers recent incidents.
  name: Pingoru Providers Recent Incidents API
  slug: pingoru-io-providers-recent-incidents-api
- baseURL: https://pingoru.io
  baseurl_source: declared
  description: The search API from Pingoru, for search.
  name: Pingoru Search API
  slug: pingoru-io-search-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/pingoru-io/agentic-access/pingoru-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pingoru-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/pingoru-io/rate-limits/pingoru-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pingoru-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pingoru-io/plans/pingoru-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pingoru-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/rules/pingoru-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pingoru-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/json-ld/pingoru-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pingoru-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pingoru-io/vocabulary/pingoru-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pingoru-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pingoru-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/data-model/pingoru-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pingoru-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/conventions/pingoru-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pingoru-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pingoru-io/security/pingoru-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pingoru-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pingoru-io/authentication/pingoru-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pingoru-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/lifecycle/pingoru-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pingoru-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/errors/pingoru-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pingoru-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pingoru-io/conformance/pingoru-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pingoru-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pingoru-io/llms/pingoru-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingoru-io-llms.txt
- group: other
  href: https://artifacts.apis.io/pingoru-io/a2a/pingoru-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pingoru-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/pingoru-io/mcp/pingoru-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pingoru-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pingoru-io/mcp/pingoru-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pingoru-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pingoru-io/well-known/pingoru-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pingoru-io-security.txt
- group: agent
  href: https://artifacts.apis.io/pingoru-io/well-known/pingoru-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pingoru-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pingoru-io/hosts/pingoru-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pingoru-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pingoru-io/integrations/pingoru-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pingoru-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pingoru-io/vendors/pingoru-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pingoru-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pingoru-io/security/pingoru-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pingoru-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pingoru-io/security/pingoru-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingoru-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pingoru.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pingoru.io/support
- group: start
  title: ''
  type: GettingStarted
  url: https://pingoru.io/support/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://pingoru.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pingoru.io/signup
- group: start
  title: ''
  type: Login
  url: https://pingoru.io/login
- group: operate
  title: ''
  type: Support
  url: https://pingoru.io/contact
- group: company
  title: ''
  type: Blog
  url: https://pingoru.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingoru.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingoru.io/privacy
created: '2026-12-25'
description: Pingoru is a Canadian third-party status-monitoring SaaS that polls the official status pages of thousands of cloud and SaaS vendors on a five-minute cycle and alerts teams by email, Slack, Discord, Microsoft Teams or signed webhook when a vendor reports an incident. It publishes a free read-only REST API with an OpenAPI description, a public no-key MCP server, a key-gated Pro MCP server, an A2A agent, an agent skill and an llms.txt, aimed at AI agents answering whether a vendor is down.
jsonld:
- class_count: 2
  name: Pingoru Io Context
  property_count: 6
  slug: pingoru-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at pingoru.io over streamable HTTP; 10 tools listed.
  name: Pingoru MCP servers
  slug: io-pingoru-status-public
modified: '2026-12-25'
name: Pingoru
nav: Providers
network: true
overview: 'Pingoru publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Providers API, Providers Recent Incidents API, Search API, and 2 more. Tagged areas include Company, Status Pages, Monitoring, Incidents, and Uptime.


  The Pingoru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pingoru''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, engineering blog, and 28 more developer resources.'
plans:
- name: Pingoru Plans Pricing
  plan_count: 4
  slug: pingoru-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Pingoru Rate Limits
  slug: pingoru-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Pingoru API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: pingoru-io-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.0
    developer_ergonomics: 41.3
    discoverability: 81.7
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Pingoru Authentication
  slug: pingoru-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pingoru Domain Security
  slug: pingoru-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pingoru Vulnerability Disclosure
  slug: pingoru-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: check-vendor-status
  slug: pingoru-io-check-vendor-status
  url: https://artifacts.apis.io/pingoru-io/skills/pingoru-io-check-vendor-status.md
- name: uptime-report
  slug: pingoru-io-uptime-report
  url: https://artifacts.apis.io/pingoru-io/skills/pingoru-io-uptime-report.md
slug: pingoru-io
tags:
- Company
- Status Pages
- Monitoring
- Incidents
- Uptime
- MCP
- Agents
- Software-as-a-Service
website: https://pingoru.io/
---
