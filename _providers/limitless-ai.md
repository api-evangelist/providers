---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Limitless Agentic Access
  operation_count: 8
  slug: limitless-ai-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: Wearable AI pendant that captures ambient audio, transcribes it, and stores it as Lifelogs in the user's Limitless account.
  name: Limitless Pendant
  slug: pendant
- description: Software assistant for meetings — transcripts, summaries, and Ask AI chat over personal memory. Available across desktop and mobile.
  name: Limitless Meeting Assistant
  slug: meeting-assistant
- description: Hosted Model Context Protocol endpoint that connects Claude and other MCP-compatible clients to the user's Limitless memory.
  name: Limitless MCP Server
  slug: mcp-server
- baseURL: https://api.limitless.ai
  baseurl_source: declared
  description: The Chats API from Limitless — 2 operation(s) for chats.
  name: Limitless Chats API
  slug: limitless-ai-chats-api
- baseURL: https://api.limitless.ai
  baseurl_source: declared
  description: The Download Audio API from Limitless — 1 operation(s) for download audio.
  name: Limitless Download Audio API
  slug: limitless-ai-download-audio-api
- baseURL: https://api.limitless.ai
  baseurl_source: declared
  description: The Lifelogs API from Limitless — 2 operation(s) for lifelogs.
  name: Limitless Lifelogs API
  slug: limitless-ai-lifelogs-api
- baseURL: https://api.limitless.ai
  baseurl_source: declared
  description: The Limitless Developer API API from Limitless — 1 operation(s) for limitless developer api.
  name: Limitless Developer API
  slug: limitless-ai-limitless-developer-api-api
artifact_total: 24
collections:
- collection_type: open
  name: Limitless Developer Chats API
  slug: open-limitless-ai-chats-api
- collection_type: open
  name: Limitless Developer Chats Download Audio API
  slug: open-limitless-ai-download-audio-api
- collection_type: open
  name: Limitless Developer Chats Lifelogs API
  slug: open-limitless-ai-lifelogs-api
- collection_type: open
  name: Limitless Developer Chats Limitless Developer API API
  slug: open-limitless-ai-limitless-developer-api-api
- collection_type: open
  name: Limitless Developer API
  slug: open-limitless-ai
common:
- group: agent
  href: https://artifacts.apis.io/limitless-ai/agentic-access/limitless-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limitless-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/limitless-ai/security/limitless-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limitless-ai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/limitless-ai
- group: company
  title: ''
  type: Website
  url: https://www.limitless.ai/
- group: other
  title: ''
  type: Developers
  url: https://www.limitless.ai/developers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/limitless-ai-inc
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.limitless.ai/v1/openapi.yml
- group: commercial
  href: https://artifacts.apis.io/limitless-ai/plans/limitless-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limitless-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/limitless-ai/rate-limits/limitless-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/limitless-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/limitless-ai/finops/limitless-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/limitless-ai-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.limitless.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.limitless.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.limitless.ai/developers#endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://www.limitless.ai/developers#setup
- group: start
  title: ''
  type: SignUp
  url: https://app.limitless.ai
- group: start
  title: ''
  type: Login
  url: https://app.limitless.ai
- group: operate
  title: ''
  type: Support
  url: https://www.limitless.ai/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.limitless.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.limitless.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.limitless.ai/privacy-policy
- group: commercial
  title: ''
  type: Privacy
  url: https://www.limitless.ai/privacy
- group: company
  title: ''
  type: About
  url: https://www.limitless.ai/about
- group: company
  title: ''
  type: Careers
  url: https://www.limitless.ai/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limitless-ai-inc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/limitless-ai-inc/limitless-api-examples
- group: agent
  href: https://artifacts.apis.io/limitless-ai/mcp/limitless-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/limitless-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/limitless-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/limitless-ai/llms/limitless-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limitless-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/limitless-ai/authentication/limitless-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limitless-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/limitless-ai/scopes/limitless-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/limitless-ai-scopes.yml
- group: other
  href: https://artifacts.apis.io/limitless-ai/well-known/limitless-ai-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/limitless-ai-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/limitless-ai/well-known/limitless-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limitless-ai-well-known.yml
- group: design
  href: https://artifacts.apis.io/limitless-ai/conventions/limitless-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/limitless-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/limitless-ai/conformance/limitless-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limitless-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/limitless-ai/lifecycle/limitless-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/limitless-ai-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.limitless.ai/
- group: design
  href: https://artifacts.apis.io/limitless-ai/errors/limitless-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limitless-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limitless-ai/data-model/limitless-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/limitless-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/limitless-ai/packages/limitless-ai-packages.yml
  title: ''
  type: Packages
  url: packages/limitless-ai-packages.yml
- group: other
  href: https://artifacts.apis.io/limitless-ai/overlays/limitless-ai-developer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/limitless-ai-developer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/limitless-ai/privacy/limitless-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/limitless-ai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/limitless-ai/deprecation/limitless-ai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/limitless-ai-deprecation-policy.yml
created: '2026-05-23'
description: Limitless is a personalized AI for meetings with a software assistant and the Limitless Pendant wearable that captures conversations as Lifelogs. The Limitless Developer API gives users programmatic access to their own Lifelogs, Ask AI chat history, and audio downloads, with an MCP endpoint that lets Claude and other MCP-compatible tools query Limitless memory directly. The OpenAPI spec is published and example code is hosted on GitHub.
finops:
- has_sources: false
  method: generated
  name: Limitless Finops
  primary_unit: ''
  service_category: API
  slug: limitless-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/limitless-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.limitless.ai over HTTP.
  name: Limitless MCP Server
  slug: limitless
modified: '2026-09-16'
name: Limitless
nav: Providers
network: true
overview: 'Limitless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Chats API, Download Audio API, Lifelogs API, and 4 more. Tagged areas include Artificial Intelligence, Wearables, Pendant, Meeting Notes, and Lifelogs.


  The Limitless catalog on APIs.io includes 1 Spectral governance ruleset.


  Limitless'' developer surface includes GitHub presence, documentation, API reference, getting-started guide, signup flow, support, privacy policy, and 35 more developer resources.'
plans:
- name: Limitless Plans Pricing
  plan_count: 1
  slug: limitless-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Limitless Rate Limits
  slug: limitless-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Limitless API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 1
  slug: limitless-ai-rules
scopes:
- name: Limitless Scopes
  scope_count: 4
  slug: limitless-ai-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 40.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.91
  coverage:
    artifact_dirs: 32
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 49.8
    developer_ergonomics: 55.2
    discoverability: 66.7
    operational_transparency: 21.4
  previous_composite: 41.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/limitless-ai/limitless-ai-2026-07-25T225205.png
security:
- kind: authentication
  name: Limitless Authentication
  slug: limitless-ai-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Limitless Domain Security
  slug: limitless-ai-domain-security
  summary_line: DNSSEC · DMARC
skill_count: 3
skills:
- name: Export and erase Limitless data
  slug: limitless-ai-export-and-erase
  url: https://artifacts.apis.io/limitless-ai/skills/limitless-ai-export-and-erase.md
- name: Review Limitless Ask AI chats
  slug: limitless-ai-review-ask-ai-chats
  url: https://artifacts.apis.io/limitless-ai/skills/limitless-ai-review-ask-ai-chats.md
- name: Search and read Limitless lifelogs
  slug: limitless-ai-search-lifelogs
  url: https://artifacts.apis.io/limitless-ai/skills/limitless-ai-search-lifelogs.md
slug: limitless-ai
tags:
- Artificial Intelligence
- Wearables
- Pendant
- Meeting Notes
- Lifelogs
- Personal AI
- MCP
- OpenAPI
website: https://www.limitless.ai/
---
