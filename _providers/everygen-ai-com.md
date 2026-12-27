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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 50.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://everygen-ai.com/api/automation/v1
  baseurl_source: declared
  description: REST API for starting EveryGen image and video generations, checking their progress, listing completed media and reading the account's available credits. Each request carries a caller-supplied request
  name: EveryGen Automation API
  slug: everygen-ai-api
- description: 'Official remote MCP server for EveryGen AI over Streamable HTTP. Assistants sign in with OAuth, check current models, prepare a credit quote, create images, videos, voiceovers, music and Studio films '
  name: EveryGen MCP Server
  slug: everygen-mcp-server
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/everygen-ai-com/rate-limits/everygen-ai-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everygen-ai-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/rules/everygen-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/everygen-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/json-ld/everygen-ai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/everygen-ai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/vocabulary/everygen-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/everygen-ai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/everygen-ai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/data-model/everygen-ai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everygen-ai-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/everygen-ai-com/changelog/everygen-ai-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/everygen-ai-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/conventions/everygen-ai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/everygen-ai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/conventions/everygen-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everygen-ai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/everygen-ai-com/authentication/everygen-ai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everygen-ai-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everygen-ai-com/scopes/everygen-ai-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everygen-ai-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/lifecycle/everygen-ai-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everygen-ai-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/errors/everygen-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everygen-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everygen-ai-com/conformance/everygen-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everygen-ai-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/everygen-ai-com/integrations/everygen-ai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/everygen-ai-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/plans/everygen-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everygen-ai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/everygen-ai-com/llms/everygen-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everygen-ai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/everygen-ai-com/well-known/everygen-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/everygen-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/hosts/everygen-ai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/everygen-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/vendors/everygen-ai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/everygen-ai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://everygen-ai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://everygen-ai.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/everygen-ai-com/security/everygen-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everygen-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://everygen-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://everygen-ai.com/docs
- group: company
  title: ''
  type: Blog
  url: https://everygen-ai.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://everygen-ai.com/pricing
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/terms/everygen-ai-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/everygen-ai-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/privacy/everygen-ai-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everygen-ai-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/everygen-ai-com/eligibility/everygen-ai-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/everygen-ai-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/everygen-ai-com/ai-preferences/everygen-ai-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/everygen-ai-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/everygen-ai-com/data-license/everygen-ai-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/everygen-ai-com-data-license.yml
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/bytevirts/everygen-integrations/blob/main/API.md
- group: start
  title: ''
  type: GettingStarted
  url: https://everygen-ai.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://everygen-ai.com/contact
- group: company
  title: ''
  type: About
  url: https://everygen-ai.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/everygenai
- group: operate
  title: ''
  type: ChangeLog
  url: https://everygen-ai.com/updates
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://everygen-ai.com/acceptable-use-policy
- group: build
  title: ''
  type: Integrations
  url: https://everygen-ai.com/integrations/shopify
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://everygen-ai.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://everygen-ai.com/terms-of-service
created: '2026-11-07'
description: EveryGen AI is a web-based creative studio for making videos, images, voiceovers, music and motion graphics with generative AI. EveryGen Studio plans and assembles multi-scene films, and separate workspaces cover product ads, shorts and single clips. It publishes an official remote MCP server so assistants such as Claude, ChatGPT and Cursor can create media in a signed-in account, and a documented Automation API for starting image and video generations and tracking them. Both use OAuth and the account's existing credits.
image: https://everygen-ai.com/logo.png
json_schemas:
- name: Generation
  property_count: 14
  slug: everygen-ai-com-generation
- name: GetAccountResponse
  property_count: 4
  slug: everygen-ai-com-get-account-response
- name: GetGenerationsResponse
  property_count: 2
  slug: everygen-ai-com-get-generations-response
- name: PostGenerationsRequest
  property_count: 3
  slug: everygen-ai-com-post-generations-request
jsonld:
- class_count: 7
  name: Everygen Ai Com Context
  property_count: 29
  slug: everygen-ai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at everygen-ai.com over streamable HTTP requiring OAuth; 18 tools listed.
  name: EveryGen MCP Server
  slug: everygen-mcp-server
modified: '2026-12-25'
name: EveryGen AI
nav: Providers
network: true
overview: 'EveryGen AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including EveryGen Automation API, and 1 more. Tagged areas include Artificial Intelligence, Video Generation, Image Generation, Audio Generation, and Creative Studio.


  The EveryGen AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EveryGen AI''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, API reference, getting-started guide, and 35 more developer resources.'
plans:
- name: EveryGen AI Plans Pricing
  plan_count: 5
  slug: everygen-ai-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: EveryGen AI Rate Limits
  slug: everygen-ai-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: EveryGen AI API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: everygen-ai-com-rules
scopes:
- name: EveryGen AI Scopes
  scope_count: 6
  slug: everygen-ai-com-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 17.9
      score: 32.9
      weight: 0.15
    base: 46.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.64
  coverage:
    artifact_dirs: 32
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.1
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 29.6
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EveryGen AI Authentication
  slug: everygen-ai-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: EveryGen AI Domain Security
  slug: everygen-ai-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: create-media
  slug: create-media
  url: https://artifacts.apis.io/everygen-ai-com/skills/create-media.md
- name: everygen-ai-com-generate-and-track-media
  slug: everygen-ai-com-generate-and-track-media
  url: https://artifacts.apis.io/everygen-ai-com/skills/everygen-ai-com-generate-and-track-media.md
slug: everygen-ai-com
tags:
- Artificial Intelligence
- Video Generation
- Image Generation
- Audio Generation
- Creative Studio
- Machine Learning
website: https://everygen-ai.com/
---
