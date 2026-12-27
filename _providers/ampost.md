---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Ampost API as documented publicly: 81 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Ampost API
  slug: ampost-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/ampost/capabilities/ampost-capability-edges.yml
  title: Ampost Business Capability Map
  type: CapabilityMap
  url: capabilities/ampost-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/ampost/rate-limits/ampost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ampost-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ampost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ampost/plans/ampost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ampost-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ampost/rules/ampost-rules.yml
  title: ''
  type: Spectral
  url: rules/ampost-rules.yml
- group: design
  href: https://artifacts.apis.io/ampost/json-ld/ampost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ampost-context.jsonld
- group: design
  href: https://artifacts.apis.io/ampost/vocabulary/ampost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ampost-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ampost/data-model/ampost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ampost-data-model.yml
- group: design
  href: https://artifacts.apis.io/ampost/conventions/ampost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ampost-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ampost/authentication/ampost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ampost-authentication.yml
- group: design
  href: https://artifacts.apis.io/ampost/conformance/ampost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ampost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ampost/llms/ampost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ampost-llms.txt
- group: agent
  href: https://artifacts.apis.io/ampost/well-known/ampost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ampost-well-known.yml
- group: other
  href: https://artifacts.apis.io/ampost/hosts/ampost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ampost-hosts.yml
- group: other
  href: https://artifacts.apis.io/ampost/vendors/ampost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ampost-vendors.yml
- group: build
  href: https://artifacts.apis.io/ampost/packages/ampost-packages.yml
  title: ''
  type: SDKs
  url: packages/ampost-packages.yml
- group: build
  href: https://artifacts.apis.io/ampost/packages/ampost-packages.yml
  title: ''
  type: Packages
  url: packages/ampost-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://ampost.io/status
- group: start
  title: ''
  type: Login
  url: https://ampost.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ampost-io
- group: start
  title: ''
  type: GettingStarted
  url: https://ampost.io/docs#quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ampost.io`
- group: auth
  href: https://artifacts.apis.io/ampost/security/ampost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ampost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ampost.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ampost.io/docs
- group: company
  title: ''
  type: Blog
  url: https://ampost.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ampost.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ampost.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ampost.io/tos
- group: operate
  title: ''
  type: Support
  url: https://ampost.io/contact
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ampost-io/ampost-skills
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://ampost.io/openapi.json
  - status: null
    url: https://api.ampost.io/openapi.json
  - status: 401
    url: https://ampost.io/mcp
  - status: 401
    url: https://api.ampost.io/mcp
  - status: 200
    url: https://ampost.io/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Ampost provides a unified social media publishing API with an MCP server, enabling developers and AI agents to publish, schedule, and manage posts across platforms such as Instagram, Facebook, LinkedIn, TikTok, Threads, X, YouTube, Pinterest, Bluesky, Telegram, and Discord. Built by Amlabs in Gdynia, Poland, the service offers REST and MCP interfaces, detailed documentation, and tools for integration, targeting SaaS tools, agencies, and content creators.
image: https://ampost.io/og-image.png
json_schemas:
- name: PatchApiWebhooksEndpointsWebhookidRequest
  property_count: 5
  slug: ampost-patch-api-webhooks-endpoints-webhookid-request
- name: PostApiFeedbackRequest
  property_count: 8
  slug: ampost-post-api-feedback-request
- name: PostFeedbackRequest
  property_count: 8
  slug: ampost-post-feedback-request
- name: PostFeedbackResponse
  property_count: 4
  slug: ampost-post-feedback-response
- name: PostMediaUploadsResponse
  property_count: 6
  slug: ampost-post-media-uploads-response
- name: PostPostsRequest
  property_count: 5
  slug: ampost-post-posts-request
jsonld:
- class_count: 70
  name: Ampost Context
  property_count: 66
  slug: ampost-context
layout: provider
modified: '2026-11-24'
name: Ampost
nav: Providers
network: true
overview: 'Ampost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media API, Unified Publishing, Developers, AI Agents, and Software-as-a-Service.


  The Ampost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ampost''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, support, and 25 more developer resources.'
plans:
- name: Ampost Plans Pricing
  plan_count: 4
  slug: ampost-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Ampost Rate Limits
  slug: ampost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ampost API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 4
  slug: ampost-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 47.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 33.7
    developer_ergonomics: 57.4
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ampost/ampost-2026-12-08T192152.png
security:
- kind: authentication
  name: Ampost Authentication
  slug: ampost-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ampost Domain Security
  slug: ampost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-accounts
  slug: ampost-get-accounts
  url: https://artifacts.apis.io/ampost/skills/ampost-get-accounts.md
slug: ampost
tags:
- Social Media API
- Unified Publishing
- Developers
- AI Agents
- Software-as-a-Service
- Agencies
- OAuth
- Scheduling
website: https://ampost.io/
---
