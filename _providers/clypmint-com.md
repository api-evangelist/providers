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
  - scopes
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Clypmint Agentic Access
  operation_count: 28
  slug: clypmint-com-agentic-access
  summary_line: 28 operations · 16 acting
api_count: 1
apis:
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Assets API from Clypmint — 1 operation(s) for assets.
  name: Clypmint Assets API
  slug: clypmint-com-assets-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Content Plans API from Clypmint — 5 operation(s) for content plans.
  name: Clypmint Content Plans API
  slug: clypmint-com-content-plans-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Me API from Clypmint — 1 operation(s) for me.
  name: Clypmint Me API
  slug: clypmint-com-me-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Memory API from Clypmint — 2 operation(s) for memory.
  name: Clypmint Memory API
  slug: clypmint-com-memory-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Openapi.json API from Clypmint — 1 operation(s) for openapi.json.
  name: Clypmint Openapi.json API
  slug: clypmint-com-openapi-json-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Schedule API from Clypmint — 1 operation(s) for schedule.
  name: Clypmint Schedule API
  slug: clypmint-com-schedule-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Styles API from Clypmint — 1 operation(s) for styles.
  name: Clypmint Styles API
  slug: clypmint-com-styles-api
- baseURL: https://clypmint.com/api/v1
  baseurl_source: declared
  description: The Videos API from Clypmint — 13 operation(s) for videos.
  name: Clypmint Videos API
  slug: clypmint-com-videos-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/clypmint-com/capabilities/clypmint-com-capability-edges.yml
  title: Clypmint Business Capability Map
  type: CapabilityMap
  url: capabilities/clypmint-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clypmint-com/agentic-access/clypmint-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clypmint-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clypmint-com/rate-limits/clypmint-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clypmint-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clypmint-com/plans/clypmint-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clypmint-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/rules/clypmint-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clypmint-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/json-ld/clypmint-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clypmint-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clypmint-com/vocabulary/clypmint-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clypmint-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clypmint-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/data-model/clypmint-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clypmint-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/clypmint-com/cli/clypmint-com-cli.yml
  title: ''
  type: CLI
  url: cli/clypmint-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/clypmint-com/changelog/clypmint-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clypmint-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/conventions/clypmint-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/clypmint-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/conventions/clypmint-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clypmint-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clypmint-com/scopes/clypmint-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clypmint-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clypmint-com/lifecycle/clypmint-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clypmint-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/lifecycle/clypmint-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clypmint-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/errors/clypmint-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clypmint-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/errors/clypmint-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clypmint-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clypmint-com/conformance/clypmint-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clypmint-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/clypmint-com/overlays/clypmint-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clypmint-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clypmint-com/llms/clypmint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clypmint-com-llms.txt
- group: build
  href: https://artifacts.apis.io/clypmint-com/mcp/clypmint-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clypmint-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clypmint-com/mcp/clypmint-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clypmint-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clypmint-com/well-known/clypmint-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clypmint-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/clypmint-com/hosts/clypmint-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clypmint-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/clypmint-com/integrations/clypmint-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clypmint-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clypmint-com/vendors/clypmint-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clypmint-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/clypmint-com/packages/clypmint-com-packages.yml
  title: ''
  type: SDKs
  url: packages/clypmint-com-packages.yml
- group: build
  href: https://artifacts.apis.io/clypmint-com/packages/clypmint-com-packages.yml
  title: ''
  type: Packages
  url: packages/clypmint-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://clypmint.com/integrations
- group: auth
  href: https://artifacts.apis.io/clypmint-com/authentication/clypmint-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clypmint-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clypmint-com/security/clypmint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clypmint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clypmint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clypmint.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://clypmint.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://clypmint.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://clypmint.com/pricing
- group: start
  title: ''
  type: Login
  url: https://clypmint.com/login
- group: operate
  title: ''
  type: FAQ
  url: https://clypmint.com/faq
- group: company
  title: ''
  type: About
  url: https://clypmint.com/about
- group: operate
  title: ''
  type: Support
  url: mailto:parker@clypmint.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clypmint
- group: company
  title: ''
  type: Twitter
  url: https://x.com/clypmint
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clypmint.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clypmint.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/clypmint-com/terms/clypmint-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clypmint-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clypmint-com/privacy/clypmint-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clypmint-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clypmint-com/eligibility/clypmint-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clypmint-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clypmint-com/ai-preferences/clypmint-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clypmint-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clypmint-com/data-license/clypmint-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clypmint-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clypmint/clypmint-broll
created: '2026-11-04'
description: Clypmint is an AI video editor operated by founder Parker Nuttall. It takes footage you shot (talking-head takes, podcasts, webinars, course lessons, streams) or just an idea or script, and returns a finished edit with cuts, captions, B-roll and motion graphics in a style you pick or copy from a reference video, for YouTube, Shorts, ads or LinkedIn. Developers and agents can drive it through a remote MCP server at https://clypmint.com/mcp (Streamable HTTP, OAuth 2.1) and a published REST API (OpenAPI at /api/v1/openapi.json); paid plans start at $29 a month.
image: https://clypmint.com/clypmint-social-card.png
json_schemas:
- name: Change
  property_count: 7
  slug: clypmint-com-change
- name: Profile
  property_count: 8
  slug: clypmint-com-profile
- name: Result
  property_count: 0
  slug: clypmint-com-result
- name: StyleCopy
  property_count: 3
  slug: clypmint-com-style-copy
- name: StyleList
  property_count: 2
  slug: clypmint-com-style-list
- name: VideoList
  property_count: 1
  slug: clypmint-com-video-list
- name: VideoStatus
  property_count: 16
  slug: clypmint-com-video-status
jsonld:
- class_count: 11
  name: Clypmint Com Context
  property_count: 44
  slug: clypmint-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at clypmint.com over streamable HTTP requiring OAuth; 44 tools listed.
  name: Clypmint MCP Server
  slug: clypmint
modified: '2026-11-04'
name: Clypmint
nav: Providers
network: true
overview: 'Clypmint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Assets API, Content Plans API, Me API, and 5 more. Tagged areas include Company, AI Video Editing, Video, Generative AI, and Content Creation.


  The Clypmint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clypmint''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, pricing, FAQ, and 44 more developer resources.'
plans:
- name: Clypmint Plans Pricing
  plan_count: 4
  slug: clypmint-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Clypmint Rate Limits
  slug: clypmint-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Clypmint API Rules
  rule_count: 47
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 9
  slug: clypmint-com-rules
scopes:
- name: Clypmint Scopes
  scope_count: 2
  slug: clypmint-com-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 17.9
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 69.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Clypmint Authentication
  slug: clypmint-com-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Clypmint Domain Security
  slug: clypmint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: make-faceless-video
  slug: clypmint-com-make-faceless-video
  url: https://artifacts.apis.io/clypmint-com/skills/clypmint-com-make-faceless-video.md
- name: manage-brand-memory
  slug: clypmint-com-manage-brand-memory
  url: https://artifacts.apis.io/clypmint-com/skills/clypmint-com-manage-brand-memory.md
- name: plan-and-post-content-calendar
  slug: clypmint-com-plan-and-post-content-calendar
  url: https://artifacts.apis.io/clypmint-com/skills/clypmint-com-plan-and-post-content-calendar.md
- name: review-and-restore-video-versions
  slug: clypmint-com-review-and-restore-video-versions
  url: https://artifacts.apis.io/clypmint-com/skills/clypmint-com-review-and-restore-video-versions.md
slug: clypmint-com
tags:
- Company
- AI Video Editing
- Video
- Generative AI
- Content Creation
- MCP
- Creator Tools
- Short-Form Video
website: https://clypmint.com/
---
