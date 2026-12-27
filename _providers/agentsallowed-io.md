---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Agents Allowed Agentic Access
  operation_count: 10
  slug: agentsallowed-io-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server, no sign-in, exposing tools to check one or several websites for their AI-agent policy and official agent routes before acting, and to suggest a brand or correction f
  name: Agents Allowed MCP Server
  slug: mcp-server
- description: A2A JSON-RPC agent (A2A 1.0 with 0.3 compatibility) that takes domains in a message and replies directly with a text summary and the matching directory records. No tasks, streaming or push notificatio
  name: Agents Allowed A2A Agent
  slug: a2a-agent
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The All.csv API from Agents Allowed, for all.csv.
  name: Agents Allowed All.csv API
  slug: agentsallowed-io-all-csv-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The All.json API from Agents Allowed, for all.json.
  name: Agents Allowed All.json API
  slug: agentsallowed-io-all-json-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Changes API from Agents Allowed, for changes.
  name: Agents Allowed Changes API
  slug: agentsallowed-io-changes-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Changes.json API from Agents Allowed, for changes.json.
  name: Agents Allowed Changes.json API
  slug: agentsallowed-io-changes-json-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Check API from Agents Allowed, for check.
  name: Agents Allowed Check API
  slug: agentsallowed-io-check-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Domains API from Agents Allowed, for domains.
  name: Agents Allowed Domains API
  slug: agentsallowed-io-domains-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Index.json API from Agents Allowed, for index.json.
  name: Agents Allowed Index.json API
  slug: agentsallowed-io-index-json-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Reports API from Agents Allowed, for reports.
  name: Agents Allowed Reports API
  slug: agentsallowed-io-reports-api
- baseURL: https://agentsallowed.io
  baseurl_source: declared
  description: The Submissions API from Agents Allowed, for submissions.
  name: Agents Allowed Submissions API
  slug: agentsallowed-io-submissions-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/agentsallowed-io/agentic-access/agentsallowed-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentsallowed-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/agentsallowed-io/rate-limits/agentsallowed-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentsallowed-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentsallowed-io/plans/agentsallowed-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsallowed-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentsallowed-io/rules/agentsallowed-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentsallowed-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/agentsallowed-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentsallowed-io/conventions/agentsallowed-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsallowed-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentsallowed-io/authentication/agentsallowed-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsallowed-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/agentsallowed-io/lifecycle/agentsallowed-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agentsallowed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentsallowed-io/lifecycle/agentsallowed-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentsallowed-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentsallowed-io/errors/agentsallowed-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentsallowed-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentsallowed-io/conformance/agentsallowed-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsallowed-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentsallowed-io/overlays/agentsallowed-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/agentsallowed-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/agentsallowed-io/llms/agentsallowed-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsallowed-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agentsallowed-io/a2a/agentsallowed-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentsallowed-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentsallowed-io/mcp/agentsallowed-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/agentsallowed-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentsallowed-io/mcp/agentsallowed-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentsallowed-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentsallowed-io/well-known/agentsallowed-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsallowed-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsallowed-io/hosts/agentsallowed-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentsallowed-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentsallowed-io/vendors/agentsallowed-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentsallowed-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentsallowed-io/security/agentsallowed-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsallowed-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsallowed.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agentsallowed.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://agentsallowed.io/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://agentsallowed.io/developers/
- group: operate
  title: ''
  type: Support
  url: https://agentsallowed.io/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsallowed.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsallowed.io/privacy/
- group: company
  title: ''
  type: About
  url: https://agentsallowed.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentsallowed.io/privacy/
created: '2026-12-24'
description: Agents Allowed is an independent, Ottawa-based directory that tracks which consumer websites let AI agents browse, shop, book or log in, and lists each brand's official agent routes (UCP, ACP, MCP, A2A, Visa Trusted Agent Protocol, partner apps and APIs) with dated sources. It publishes a free, read-only, no-key lookup API, a remote MCP server and an A2A agent so agents can check a site's policy before acting on it.
image: https://agentsallowed.io/icon-192.png
json_schemas:
- name: Agents Allowed domain record
  property_count: 32
  slug: agentsallowed-io-record
- name: Agents Allowed submission (POST /api/v1/submissions, MCP submit_update)
  property_count: 8
  slug: agentsallowed-io-submission
layout: provider
mcp_servers:
- description: Remote MCP server at agentsallowed.io over streamable HTTP; 3 tools listed.
  name: Agents Allowed MCP Server
  slug: io-agentsallowed-lookup
- description: ''
  name: MCP registry manifest (server.json)
  slug: mcp-registry-manifest-server-json
modified: '2026-12-24'
name: Agents Allowed
nav: Providers
network: true
overview: 'Agents Allowed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including All.csv API, All.json API, Changes API, and 8 more. Tagged areas include Company, AI Agents, Agent Access, Directory, and MCP.


  The Agents Allowed catalog on APIs.io includes 1 Spectral governance ruleset.


  Agents Allowed''s developer surface includes authentication, documentation, API reference, support, and 25 more developer resources.'
plans:
- name: Agents Allowed Plans Pricing
  plan_count: 1
  slug: agentsallowed-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Agents Allowed Rate Limits
  slug: agentsallowed-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Agents Allowed API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: agentsallowed-io-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.36
      facet: regulatory
      mean: 13.3
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 54.6
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Agents Allowed Authentication
  slug: agentsallowed-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agents Allowed Domain Security
  slug: agentsallowed-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: check-site-before-acting
  slug: agentsallowed-io-check-site-before-acting
  url: https://artifacts.apis.io/agentsallowed-io/skills/agentsallowed-io-check-site-before-acting.md
- name: submit-update
  slug: agentsallowed-io-submit-update
  url: https://artifacts.apis.io/agentsallowed-io/skills/agentsallowed-io-submit-update.md
- name: sync-dataset
  slug: agentsallowed-io-sync-dataset
  url: https://artifacts.apis.io/agentsallowed-io/skills/agentsallowed-io-sync-dataset.md
slug: agentsallowed-io
tags:
- Company
- AI Agents
- Agent Access
- Directory
- MCP
- A2A
- Agentic Commerce
- Open Data
website: https://agentsallowed.io/
---
