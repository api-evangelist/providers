---
access_model:
  confidence: medium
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Sprkly Agentic Access
  operation_count: 13
  slug: sprkly-app-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Connections API from Sprkly — 1 operation(s) for connections.
  name: Sprkly Connections API
  slug: sprkly-app-connections-api
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Health API from Sprkly — 1 operation(s) for health.
  name: Sprkly Health API
  slug: sprkly-app-health-api
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Me API from Sprkly — 1 operation(s) for me.
  name: Sprkly Me API
  slug: sprkly-app-me-api
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Media API from Sprkly — 3 operation(s) for media.
  name: Sprkly Media API
  slug: sprkly-app-media-api
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Posts API from Sprkly — 3 operation(s) for posts.
  name: Sprkly Posts API
  slug: sprkly-app-posts-api
- baseURL: https://sprkly.app
  baseurl_source: declared
  description: The Publish API from Sprkly — 1 operation(s) for publish.
  name: Sprkly Publish API
  slug: sprkly-app-publish-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/sprkly-app/capabilities/sprkly-app-capability-edges.yml
  title: Sprkly Business Capability Map
  type: CapabilityMap
  url: capabilities/sprkly-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sprkly-app/agentic-access/sprkly-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sprkly-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sprkly-app/plans/sprkly-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sprkly-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sprkly-app/rules/sprkly-app-rules.yml
  title: ''
  type: Spectral
  url: rules/sprkly-app-rules.yml
- group: design
  href: https://artifacts.apis.io/sprkly-app/json-ld/sprkly-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sprkly-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/sprkly-app/vocabulary/sprkly-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sprkly-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sprkly-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sprkly-app/data-model/sprkly-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sprkly-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/sprkly-app/errors/sprkly-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sprkly-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sprkly-app/conformance/sprkly-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprkly-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sprkly-app/llms/sprkly-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprkly-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/sprkly-app/well-known/sprkly-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprkly-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprkly-app/hosts/sprkly-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprkly-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprkly-app/vendors/sprkly-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprkly-app-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://sprkly.app/roadmap
- group: start
  title: ''
  type: Login
  url: https://sprkly.app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.sprkly.app/
- group: auth
  href: https://artifacts.apis.io/sprkly-app/authentication/sprkly-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sprkly-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sprkly-app/security/sprkly-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprkly-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprkly.app/
- group: docs
  title: ''
  type: Documentation
  url: https://sprkly.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sprkly.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sprkly.app/docs
- group: operate
  title: ''
  type: Support
  url: https://sprkly.app/support
- group: company
  title: ''
  type: Blog
  url: https://sprkly.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprkly.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprkly.app/terms
created: '2026-11-25'
description: Sprkly is a social media scheduling and Instagram DM automation platform that helps businesses engage customers across multiple channels. It offers AI‑driven content creation, automated posting, analytics, and direct‑message automation for Instagram, TikTok, YouTube Shorts, Threads, Facebook, LinkedIn, and more. Plans range from free trials to agency‑level subscriptions, with features like AI agents integration, CSV export of analytics, and a done‑for‑you service. Sprkly operates from Singapore and provides a public REST API for developers.
image: https://sprkly.app/og.png
json_schemas:
- name: CreatePostRequest
  property_count: 12
  slug: sprkly-app-create-post-request
- name: CreatePostResponse
  property_count: 5
  slug: sprkly-app-create-post-response
- name: Me
  property_count: 3
  slug: sprkly-app-me
- name: Post
  property_count: 16
  slug: sprkly-app-post
- name: UpdatePostRequest
  property_count: 7
  slug: sprkly-app-update-post-request
- name: UpdatePostResponse
  property_count: 18
  slug: sprkly-app-update-post-response
jsonld:
- class_count: 9
  name: Sprkly App Context
  property_count: 38
  slug: sprkly-app-context
layout: provider
modified: '2026-11-25'
name: Sprkly
nav: Providers
network: true
overview: 'Sprkly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Connections API, Health API, Me API, and 3 more. Tagged areas include Social Media, Automation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  The Sprkly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sprkly''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 21 more developer resources.'
plans:
- name: Sprkly Plans Pricing
  plan_count: 5
  slug: sprkly-app-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Sprkly API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: sprkly-app-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.08
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sprkly Authentication
  slug: sprkly-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sprkly Domain Security
  slug: sprkly-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sprkly-app
tags:
- Social Media
- Automation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
website: https://sprkly.app/
---
