---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cian Agentic Access
  operation_count: 1
  slug: imcian-ai-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP, no account or key) with read-only tools to read the Cian guide, find published Cian websites and search supported sites such as the M-SParc tenant directory '
  name: Cian Public Guide and Website Search MCP Server
  slug: cian-public-guide-mcp
- description: Lets an agent authorised by a website owner through the Cian agent-access OAuth flow read the saved readiness report (original and latest scores and scan dates) for one website.
  name: Cian Agent Readiness Report API
  slug: cian-agent-readiness
- baseURL: https://imcian.ai
  baseurl_source: declared
  description: The .well Known API from Cian, for .well known.
  name: Cian .well Known API
  slug: imcian-ai-well-known-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/imcian-ai/agentic-access/imcian-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imcian-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/imcian-ai/rules/imcian-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/imcian-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/imcian-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/imcian-ai/conventions/imcian-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imcian-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/imcian-ai/authentication/imcian-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imcian-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/imcian-ai/scopes/imcian-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/imcian-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/imcian-ai/conformance/imcian-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imcian-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/imcian-ai/a2a/imcian-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/imcian-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/imcian-ai/mcp/imcian-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/imcian-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/imcian-ai/mcp/imcian-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imcian-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imcian-ai/well-known/imcian-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imcian-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/imcian-ai/hosts/imcian-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imcian-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/imcian-ai/vendors/imcian-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imcian-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/imcian-ai/security/imcian-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imcian-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imcian.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://imcian.ai/guide/
- group: start
  title: ''
  type: Login
  url: https://app.imcian.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/euros-cian
created: '2026-12-23'
description: 'Cian (Cian AI Ltd) is a Welsh AI company that turns an existing website into an AI-native website, making an AI agent the primary interface between an organisation and its customers by text or voice, in Welsh, English and other languages. It publishes a small first-party agent surface: a public product guide described by OpenAPI and served as Markdown, a hosted remote MCP server that reads the guide, finds published Cian customer websites and searches supported sites with citation URLs, an A2A agent card, agent skills, and an OAuth agent-access flow that lets a website owner authorise an agent to read a saved website readiness report.'
image: https://imcian.ai/brand/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at imcian.ai over streamable HTTP; 3 tools listed.
  name: Cian public guide and website search
  slug: cian-public-guide
- description: ''
  name: Cian MCP Server
  slug: server-card-json
modified: '2026-12-23'
name: Cian
nav: Providers
network: true
overview: 'Cian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including .well Known API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Websites, and MCP.


  The Cian catalog on APIs.io includes 1 Spectral governance ruleset.


  Cian''s developer surface includes authentication, documentation, and 16 more developer resources.'
plans:
- name: Cian Plans Pricing
  plan_count: 0
  slug: imcian-ai-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Cian Rate Limits
  slug: imcian-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Cian API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: imcian-ai-rules
scopes:
- name: Cian Scopes
  scope_count: 1
  slug: imcian-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 17.9
      score: 20.2
      weight: 0.15
    base: 29.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.68
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 4.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cian Authentication
  slug: imcian-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cian Domain Security
  slug: imcian-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: read-cian-guide
  slug: imcian-ai-read-cian-guide
  url: https://artifacts.apis.io/imcian-ai/skills/imcian-ai-read-cian-guide.md
slug: imcian-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Websites
- MCP
- A2A
- Wales
- Conversational AI
website: https://imcian.ai/
---
