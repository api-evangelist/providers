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
    agent_card: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: CleoLM Agentic Access
  operation_count: 10
  slug: cleolm-com-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- description: Remote MCP server exposing the CleoLM API operations as tools, authenticated with OAuth or clm_live_ API keys, plus a no-sign-up endpoint at https://cleolm.com/mcp/open.
  name: CleoLM MCP Server
  slug: cleolm-mcp
- baseURL: https://cleolm.com/api/v2
  baseurl_source: declared
  description: The Tools API from CleoLM — 10 operation(s) for tools.
  name: CleoLM Tools API
  slug: cleolm-com-tools-api
artifact_total: 14
common:
- group: build
  href: https://artifacts.apis.io/cleolm-com/integrations/cleolm-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleolm-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/cleolm-com/agentic-access/cleolm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleolm-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleolm-com/rate-limits/cleolm-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleolm-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleolm-com/plans/cleolm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleolm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/rules/cleolm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cleolm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/json-ld/cleolm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleolm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleolm-com/vocabulary/cleolm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleolm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cleolm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/data-model/cleolm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleolm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/conventions/cleolm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleolm-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cleolm-com/lifecycle/cleolm-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cleolm-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/lifecycle/cleolm-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleolm-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/errors/cleolm-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleolm-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/errors/cleolm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleolm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleolm-com/conformance/cleolm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleolm-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleolm-com/overlays/cleolm-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cleolm-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cleolm-com/llms/cleolm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleolm-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cleolm-com/mcp/cleolm-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cleolm-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleolm-com/mcp/cleolm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleolm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleolm-com/well-known/cleolm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleolm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleolm-com/hosts/cleolm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleolm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleolm-com/vendors/cleolm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleolm-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleolm-com/packages/cleolm-com-packages.yml
  title: ''
  type: SDKs
  url: packages/cleolm-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cleolm-com/packages/cleolm-com-packages.yml
  title: ''
  type: Packages
  url: packages/cleolm-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/cleolm-com/scopes/cleolm-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cleolm-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cleolm-com/authentication/cleolm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleolm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleolm-com/security/cleolm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleolm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleolm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cleolm.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://cleolm.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://cleolm.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleolm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleolm.com/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ibenna/cleolm-agent-kit
- group: commercial
  href: https://artifacts.apis.io/cleolm-com/terms/cleolm-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleolm-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleolm-com/privacy/cleolm-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleolm-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleolm-com/eligibility/cleolm-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleolm-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleolm-com/ai-preferences/cleolm-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleolm-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleolm-com/data-license/cleolm-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleolm-com-data-license.yml
created: '2026-11-04'
description: CleoLM (product name Cleo) is an AI service for searching and citing YouTube and podcast content. It continuously syncs transcripts from 158 top channels (such as All-In, Lex Fridman and Huberman Lab), answers questions with clickable timestamps, sends topic alerts, and transcribes any YouTube, Spotify or Apple Podcasts link or uploaded recording. For developers and agents it offers a remote MCP server at https://cleolm.com/mcp (OAuth or clm_live_ API keys, plus a no-sign-up /mcp/open endpoint), a REST API at https://cleolm.com/api/v2 with a published OpenAPI document, and credit-based Free, Pro ($25/mo) and Max ($99/mo) plans.
image: https://cleolm.com/static/images/logo-highres-2048.png
jsonld:
- class_count: 1
  name: Cleolm Com Context
  property_count: 1
  slug: cleolm-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cleolm.com requiring OAuth; 10 tools listed.
  name: CleoLM MCP Server
  slug: cleolm
modified: '2026-11-04'
name: CleoLM
nav: Providers
network: true
overview: 'CleoLM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Tools API, and 1 more. Tagged areas include Company, Artificial Intelligence, Transcription, Podcasts, and YouTube.


  The CleoLM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CleoLM''s developer surface includes authentication, documentation, pricing, and 36 more developer resources.'
plans:
- name: CleoLM Plans Pricing
  plan_count: 5
  slug: cleolm-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: CleoLM Rate Limits
  slug: cleolm-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: CleoLM API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: cleolm-com-rules
scopes:
- name: CleoLM Scopes
  scope_count: 2
  slug: cleolm-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 59.0
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CleoLM Authentication
  slug: cleolm-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CleoLM Domain Security
  slug: cleolm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: discover-sources
  slug: cleolm-com-discover-sources
  url: https://artifacts.apis.io/cleolm-com/skills/cleolm-com-discover-sources.md
- name: search-and-cite
  slug: cleolm-com-search-and-cite
  url: https://artifacts.apis.io/cleolm-com/skills/cleolm-com-search-and-cite.md
- name: transcribe-media
  slug: cleolm-com-transcribe-media
  url: https://artifacts.apis.io/cleolm-com/skills/cleolm-com-transcribe-media.md
slug: cleolm-com
tags:
- Company
- Artificial Intelligence
- Transcription
- Podcasts
- YouTube
- Search
- MCP
- Video
website: https://cleolm.com/
---
