---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: false
    agent_skills: verified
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Cleve Agentic Access
  operation_count: 15
  slug: cleve-ai-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- baseURL: https://app.cleve.ai/api/v1
  baseurl_source: declared
  description: Folders that group notes.
  name: Cleve Folders API
  slug: cleve-ai-folders-api
- baseURL: https://app.cleve.ai/api/v1
  baseurl_source: declared
  description: Markdown notes in the workspace.
  name: Cleve Notes API
  slug: cleve-ai-notes-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/cleve-ai/capabilities/cleve-ai-capability-edges.yml
  title: Cleve Business Capability Map
  type: CapabilityMap
  url: capabilities/cleve-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cleve-ai/agentic-access/cleve-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleve-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleve-ai/rate-limits/cleve-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleve-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleve-ai/plans/cleve-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleve-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/rules/cleve-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/cleve-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/json-ld/cleve-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleve-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleve-ai/vocabulary/cleve-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleve-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cleve-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/data-model/cleve-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleve-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/conventions/cleve-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleve-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.cleve.ai/security
- group: operate
  href: https://artifacts.apis.io/cleve-ai/lifecycle/cleve-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cleve-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/lifecycle/cleve-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleve-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/errors/cleve-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleve-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleve-ai/conformance/cleve-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleve-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/overlays/cleve-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cleve-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cleve-ai/llms/cleve-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleve-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/cleve-ai/a2a/cleve-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cleve-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/cleve-ai/mcp/cleve-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cleve-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleve-ai/mcp/cleve-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleve-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleve-ai/well-known/cleve-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleve-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/hosts/cleve-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleve-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cleve-ai/integrations/cleve-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleve-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/vendors/cleve-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleve-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cleve-ai/authentication/cleve-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleve-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleve-ai/security/cleve-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cleve-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cleve-ai/security/cleve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleve.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cleve.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cleve.ai/developers/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cleve.ai/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cleve.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.cleve.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.cleve.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cleve.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cleve.ai
- group: start
  title: ''
  type: Login
  url: https://app.cleve.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cleve.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleve.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.cleve.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cleve.ai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.cleve.ai/llms.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/emg9P9NbMs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleve-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Cleve-ai
- group: other
  title: ''
  type: X
  url: https://x.com/cleve_ai
- group: commercial
  href: https://artifacts.apis.io/cleve-ai/terms/cleve-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleve-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/privacy/cleve-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleve-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/compliance/cleve-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleve-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/cleve-ai/eligibility/cleve-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleve-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleve-ai/ai-preferences/cleve-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleve-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleve-ai/data-license/cleve-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleve-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cleve.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.cleve.ai/.well-known/skills/index.json
created: '2026-11-04'
description: 'Cleve (Cleve Sdn. Bhd., Malaysia, reg. 202301049149) makes an AI workspace for writing and thinking: a collaborative markdown editor and second brain where docs, research, meeting notes and ideas live together and an AI agent grounded in that context plans, writes and organises work. It connects Gmail, Google Drive, Notion and Slack, exposes workspaces to Claude, ChatGPT, Cursor and other AI apps through an MCP server, and offers a REST API (app.cleve.ai/api/v1) for reading and writing docs and folders with an API key.'
image: https://www.cleve.ai/opengraph-image
json_schemas:
- name: Folder
  property_count: 9
  slug: cleve-ai-folder
- name: NoteCreate
  property_count: 4
  slug: cleve-ai-note-create
- name: Note
  property_count: 15
  slug: cleve-ai-note
- name: NoteSearch
  property_count: 4
  slug: cleve-ai-note-search
- name: NoteSummary
  property_count: 13
  slug: cleve-ai-note-summary
- name: NoteUpdate
  property_count: 5
  slug: cleve-ai-note-update
jsonld:
- class_count: 11
  name: Cleve Ai Context
  property_count: 24
  slug: cleve-ai-context
layout: provider
mcp_servers:
- description: Cleve's official hosted MCP server. Streamable HTTP transport with OAuth 2.0 sign-in; gives an agent the docs (notes), folders, comments, sharing and publishing, skills, memory and web-fetch tools the
  name: Cleve MCP Server
  slug: cleve-mcp-server
modified: '2026-11-04'
name: Cleve
nav: Providers
network: true
overview: 'Cleve publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Folders API and Notes API. Tagged areas include Company, Artificial Intelligence, AI Agents, Writing, and Knowledge Management.


  The Cleve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cleve''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 47 more developer resources.'
plans:
- name: Cleve Plans Pricing
  plan_count: 4
  slug: cleve-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Cleve Rate Limits
  slug: cleve-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Cleve API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: cleve-ai-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.95
  coverage:
    artifact_dirs: 36
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 81.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cleve Authentication
  slug: cleve-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cleve Domain Security
  slug: cleve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cleve Trust Center
  slug: cleve-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: cleve-ai-capture-a-note-into-a-folder
  slug: cleve-ai-capture-a-note-into-a-folder
  url: https://artifacts.apis.io/cleve-ai/skills/cleve-ai-capture-a-note-into-a-folder.md
- name: cleve-ai-find-and-update-a-note
  slug: cleve-ai-find-and-update-a-note
  url: https://artifacts.apis.io/cleve-ai/skills/cleve-ai-find-and-update-a-note.md
- name: cleve-ai-publish-a-note-to-profile
  slug: cleve-ai-publish-a-note-to-profile
  url: https://artifacts.apis.io/cleve-ai/skills/cleve-ai-publish-a-note-to-profile.md
- name: cleve-ai-review-and-tidy-folders
  slug: cleve-ai-review-and-tidy-folders
  url: https://artifacts.apis.io/cleve-ai/skills/cleve-ai-review-and-tidy-folders.md
slug: cleve-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Writing
- Knowledge Management
- Note Taking
- Collaboration
- MCP
- Productivity
website: https://cleve.ai/
---
