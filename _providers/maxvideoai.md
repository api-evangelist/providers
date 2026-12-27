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
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable-http, OAuth 2.1) exposing 14 tools to plan, compare and price AI video/image models, prepare an exact quote, approve a single paid generation, and recover results into a '
  name: MaxVideoAI MCP
  slug: maxvideoai-mcp
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/maxvideoai/mcp/maxvideoai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/maxvideoai-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/maxvideoai/hosts/maxvideoai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxvideoai-hosts.yml
- group: other
  href: https://artifacts.apis.io/maxvideoai/vendors/maxvideoai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maxvideoai-vendors.yml
- group: build
  href: https://artifacts.apis.io/maxvideoai/packages/maxvideoai-packages.yml
  title: ''
  type: SDKs
  url: packages/maxvideoai-packages.yml
- group: auth
  href: https://artifacts.apis.io/maxvideoai/security/maxvideoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxvideoai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxvideoai.com
- group: docs
  title: ''
  type: Documentation
  url: https://maxvideoai.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://maxvideoai.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://maxvideoai.com/integrations/claude
- group: start
  title: ''
  type: DeveloperPortal
  url: https://maxvideoai.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://maxvideoai.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://maxvideoai.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxvideoai.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxvideoai.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://maxvideoai.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/camgraphe
- group: operate
  title: ''
  type: StatusPage
  url: https://maxvideoai.com/status
- group: auth
  href: https://artifacts.apis.io/maxvideoai/authentication/maxvideoai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maxvideoai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/maxvideoai/scopes/maxvideoai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/maxvideoai-scopes.yml
- group: design
  href: https://artifacts.apis.io/maxvideoai/conventions/maxvideoai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maxvideoai-conventions.yml
- group: design
  href: https://artifacts.apis.io/maxvideoai/conventions/maxvideoai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/maxvideoai-conventions.yml
- group: design
  href: https://artifacts.apis.io/maxvideoai/errors/maxvideoai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maxvideoai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maxvideoai/lifecycle/maxvideoai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maxvideoai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/maxvideoai/changelog/maxvideoai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maxvideoai-changelog.yml
- group: design
  href: https://artifacts.apis.io/maxvideoai/conformance/maxvideoai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maxvideoai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maxvideoai/well-known/maxvideoai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maxvideoai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/maxvideoai/llms/maxvideoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxvideoai-llms.txt
- group: agent
  href: https://artifacts.apis.io/maxvideoai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/maxvideoai/packages/maxvideoai-packages.yml
  title: ''
  type: Packages
  url: packages/maxvideoai-packages.yml
- group: commercial
  href: https://artifacts.apis.io/maxvideoai/plans/maxvideoai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maxvideoai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maxvideoai/rate-limits/maxvideoai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maxvideoai-rate-limits.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://maxvideoai.com/legal/subprocessors
- group: commercial
  href: https://artifacts.apis.io/maxvideoai/terms/maxvideoai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maxvideoai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maxvideoai/privacy/maxvideoai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maxvideoai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maxvideoai/eligibility/maxvideoai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maxvideoai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maxvideoai/ai-preferences/maxvideoai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maxvideoai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maxvideoai/data-license/maxvideoai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maxvideoai-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Documentation at https://maxvideoai.com/docs/mcp is HTML with no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://maxvideoai.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-20'
description: MaxVideoAI is a web application for multi-model AI video production (model comparisons, exact pre-generation pricing, a media library, pay-as-you-go credits), with a remote MCP integration offered as an additional surface rather than the whole product.
image: https://raw.githubusercontent.com/camgraphe/maxvideoai-plugin/main/assets/social/github-social-preview.png
layout: provider
mcp_servers:
- description: ''
  name: MaxVideoAI MCP Server
  slug: mcp
modified: '2026-10-03'
name: MaxVideoAI
nav: Providers
network: true
overview: 'MaxVideoAI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Image Generation, MCP, and Agent-Native.


  MaxVideoAI''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, authentication, changelog, and 30 more developer resources.'
plans:
- name: MaxVideoAI Plans Pricing
  plan_count: 0
  slug: maxvideoai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: MaxVideoAI Rate Limits
  slug: maxvideoai-rate-limits
scopes:
- name: MaxVideoAI Scopes
  scope_count: 4
  slug: maxvideoai-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 17.9
      score: 31.6
      weight: 0.15
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 28
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 70.0
    operational_transparency: 33.3
  previous_composite: 38.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxvideoai/maxvideoai-2026-10-11T110838.png
security:
- kind: authentication
  name: MaxVideoAI Authentication
  slug: maxvideoai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: MaxVideoAI Domain Security
  slug: maxvideoai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: generate
  slug: maxvideoai-generate
  url: https://artifacts.apis.io/maxvideoai/skills/maxvideoai-generate.md
- name: plan
  slug: maxvideoai-plan
  url: https://artifacts.apis.io/maxvideoai/skills/maxvideoai-plan.md
slug: maxvideoai
tags:
- Artificial Intelligence
- Video Generation
- Image Generation
- MCP
- Agent-Native
- Image-to-Video
- Creative Production
- Pay-as-you-go
website: https://maxvideoai.com
---
