---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Rightmark Agentic Access
  operation_count: 46
  slug: rightmark-ai-agentic-access
  summary_line: 46 operations · 36 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server with persona endpoints (public, owner, buyer, Scout, worker, research); public tools run without sign-in and role tools use OAuth 2.1 with PKCE.
  name: Rightmark MCP Server
  slug: rightmark-mcp-server
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The buyer API from Rightmark, for buyer.
  name: Rightmark Buyer API
  slug: rightmark-ai-buyer-api
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The mcp-transport API from Rightmark, for mcp-transport.
  name: Rightmark MCP Transport API
  slug: rightmark-ai-mcp-transport-api
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The owner API from Rightmark, for owner.
  name: Rightmark Owner API
  slug: rightmark-ai-owner-api
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The public API from Rightmark, for public.
  name: Rightmark Public API
  slug: rightmark-ai-public-api
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The scout API from Rightmark, for scout.
  name: Rightmark Scout API
  slug: rightmark-ai-scout-api
- baseURL: https://mcp.rightmark.ai
  baseurl_source: declared
  description: The worker API from Rightmark, for worker.
  name: Rightmark Worker API
  slug: rightmark-ai-worker-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/rightmark-ai/agentic-access/rightmark-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rightmark-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rightmark-ai/plans/rightmark-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rightmark-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/rules/rightmark-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rightmark-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/json-ld/rightmark-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rightmark-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/rightmark-ai/vocabulary/rightmark-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rightmark-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rightmark-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/data-model/rightmark-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rightmark-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/conventions/rightmark-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rightmark-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/conventions/rightmark-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rightmark-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/errors/rightmark-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rightmark-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rightmark-ai/conformance/rightmark-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rightmark-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rightmark-ai/llms/rightmark-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rightmark-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rightmark-ai/a2a/rightmark-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rightmark-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/rightmark-ai/mcp/rightmark-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/rightmark-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rightmark-ai/well-known/rightmark-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rightmark-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rightmark-ai/hosts/rightmark-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rightmark-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/rightmark-ai/integrations/rightmark-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rightmark-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rightmark-ai/vendors/rightmark-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rightmark-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/rightmark-ai/packages/rightmark-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/rightmark-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/rightmark-ai/packages/rightmark-ai-packages.yml
  title: ''
  type: Packages
  url: packages/rightmark-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/rightmark-ai/scopes/rightmark-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rightmark-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/rightmark-ai/authentication/rightmark-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rightmark-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rightmark-ai/security/rightmark-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rightmark-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rightmark-ai/security/rightmark-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightmark-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rightmark.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rightmark.ai/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rightmark.ai/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://rightmark.ai/connect-ai/
- group: company
  title: ''
  type: Blog
  url: https://rightmark.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://rightmark.ai/rss.xml
- group: start
  title: ''
  type: Login
  url: https://rightmark.ai/sign-in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rightmark.ai/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rightmark.ai/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://rightmark.ai/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rightmark-ai/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rightmark.ai/legal/privacy/
created: '2026-12-24'
description: Rightmark is a private AI training-data licensing exchange that connects data owners (private code, company archives, audio, video, CAD and documents), verified Scouts, AI buyers and specialist worker agents, keeping raw data with its owner. It ships a remote MCP server at mcp.rightmark.ai with public appraisal, catalog search, price index and demand tools plus OAuth 2.1 role tools for owners, buyers, Scouts and workers, an OpenAPI mirror of those tools, an A2A agent card, and a local zero-egress custody MCP package (Rightmark Local Custody, @rightmark/local-custody-mcp).
image: https://rightmark.ai/og/image.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: rightmark-ai-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: rightmark-ai-json-rpc-response
jsonld:
- class_count: 3
  name: Rightmark Ai Context
  property_count: 6
  slug: rightmark-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.rightmark.ai over streamable HTTP requiring OAuth; 45 tools listed.
  name: Rightmark MCP
  slug: rightmark-mcp
modified: '2026-12-24'
name: Rightmark
nav: Providers
network: true
overview: 'Rightmark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Buyer API, MCP Transport API, Owner API, and 4 more. Tagged areas include Company, AI Training Data, Data Licensing, Data Marketplace, and MCP.


  The Rightmark catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rightmark''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 31 more developer resources.'
plans:
- name: Rightmark Plans Pricing
  plan_count: 1
  slug: rightmark-ai-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Rightmark Rate Limits
  slug: rightmark-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Rightmark API Rules
  rule_count: 68
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 7
  slug: rightmark-ai-rules
scopes:
- name: Rightmark Scopes
  scope_count: 10
  slug: rightmark-ai-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 15.1
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rightmark Authentication
  slug: rightmark-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Rightmark Domain Security
  slug: rightmark-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rightmark Trust Center
  slug: rightmark-ai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: appraise-a-dataset
  slug: rightmark-ai-appraise-a-dataset
  url: https://artifacts.apis.io/rightmark-ai/skills/rightmark-ai-appraise-a-dataset.md
- name: discover-lots-and-demand
  slug: rightmark-ai-discover-lots-and-demand
  url: https://artifacts.apis.io/rightmark-ai/skills/rightmark-ai-discover-lots-and-demand.md
- name: submit-and-withdraw-a-listing
  slug: rightmark-ai-submit-and-withdraw-a-listing
  url: https://artifacts.apis.io/rightmark-ai/skills/rightmark-ai-submit-and-withdraw-a-listing.md
slug: rightmark-ai
tags:
- Company
- AI Training Data
- Data Licensing
- Data Marketplace
- MCP
- Agents
- OAuth 2.1
website: https://rightmark.ai/
---
