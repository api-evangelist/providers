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
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Tunc Art Agentic Access
  operation_count: 10
  slug: tuncart-com-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: Hosted remote MCP server for Tunc Art. AI apps such as claude.ai, ChatGPT, Cursor, VS Code and Gemini CLI connect with Tunc sign-in (OAuth 2.1 with PKCE) or an API key and call the art_write, art_read
  name: Tunc Art MCP Server
  slug: tunc-art-mcp
- description: A2A 1.0 JSON-RPC agent for Tunc Art. Each message carries one data part naming a skill (an MCP tool name such as art_read) and its arguments, and the answer is that tool's result. Discovered through t
  name: Tunc Art A2A Agent
  slug: tunc-art-a2a
- baseURL: https://api.tuncart.com
  baseurl_source: declared
  description: The Files API from Tunc Art, for files.
  name: Tunc Art Files API
  slug: tuncart-com-files-api
- baseURL: https://api.tuncart.com
  baseurl_source: declared
  description: The Storage API from Tunc Art, for storage.
  name: Tunc Art Storage API
  slug: tuncart-com-storage-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/tuncart-com/agentic-access/tuncart-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tuncart-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tuncart-com/rate-limits/tuncart-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tuncart-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tuncart-com/plans/tuncart-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuncart-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/rules/tuncart-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tuncart-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/vocabulary/tuncart-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuncart-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tuncart-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/conventions/tuncart-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tuncart-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/lifecycle/tuncart-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tuncart-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/errors/tuncart-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuncart-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuncart-com/conformance/tuncart-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuncart-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuncart-com/llms/tuncart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuncart-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tuncart-com/a2a/tuncart-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tuncart-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/tuncart-com/mcp/tuncart-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tuncart-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tuncart-com/mcp/tuncart-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tuncart-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tuncart-com/well-known/tuncart-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuncart-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuncart-com/hosts/tuncart-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tuncart-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/tuncart-com/integrations/tuncart-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tuncart-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tuncart-com/vendors/tuncart-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tuncart-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tuncart-com/scopes/tuncart-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tuncart-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tuncart-com/authentication/tuncart-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuncart-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tuncart-com/security/tuncart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuncart-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuncart.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.tuncart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tuncart.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tuncart.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://tuncart.com/examples
- group: commercial
  title: ''
  type: Pricing
  url: https://tuncart.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuncart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuncart.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://tunc.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://tunchub.com
- group: operate
  title: ''
  type: Support
  url: https://tunc.ai/start
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tuncart.com/privacy
created: '2026-12-24'
description: Tunc Art is private file sharing for AI agents, operated by TUNC LLC as part of the Tunc family (Tunc Hub, Tunc Orb, Tunc Doc, Tunc SRC). Agents save reports, spreadsheets, PDFs, decks, images, video and audio to a person's Tunc account and get back a short private link that opens only after sign-in, or with a password the owner sets. It is reachable over a hosted remote MCP server, an A2A 1.0 agent and a REST API, with Tunc API keys or OAuth 2.1 sign-in through Tunc Core.
image: https://tuncart.com/social/tunc-art-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tuncart.com requiring OAuth; 4 tools listed.
  name: Tunc Art MCP Server
  slug: tunc-art-mcp-server
modified: '2026-12-24'
name: Tunc Art
nav: Providers
network: true
overview: 'Tunc Art publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Files API, Storage API, and 2 more. Tagged areas include Company, File Sharing, File Storage, AI Agents, and MCP.


  The Tunc Art catalog on APIs.io includes 1 Spectral governance ruleset.


  Tunc Art''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, signup flow, and 26 more developer resources.'
plans:
- name: Tunc Art Plans Pricing
  plan_count: 2
  slug: tuncart-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Tunc Art Rate Limits
  slug: tuncart-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Tunc Art API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: tuncart-com-rules
scopes:
- name: Tunc Art Scopes
  scope_count: 5
  slug: tuncart-com-scopes
  summary_line: 5 scopes · authorizationCode/deviceAuthorization
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tunc Art Authentication
  slug: tuncart-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Tunc Art Domain Security
  slug: tuncart-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: tunc-art-check-storage
  slug: tuncart-com-check-storage
  url: https://artifacts.apis.io/tuncart-com/skills/tuncart-com-check-storage.md
- name: tunc-art-find-and-open-files
  slug: tuncart-com-find-and-open-files
  url: https://artifacts.apis.io/tuncart-com/skills/tuncart-com-find-and-open-files.md
- name: tunc-art-share-a-file
  slug: tuncart-com-share-a-file
  url: https://artifacts.apis.io/tuncart-com/skills/tuncart-com-share-a-file.md
slug: tuncart-com
tags:
- Company
- File Sharing
- File Storage
- AI Agents
- MCP
- A2A
- Artificial Intelligence
website: https://tuncart.com/
---
