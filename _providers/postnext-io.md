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
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: PostNext Agentic Access
  operation_count: 31
  slug: postnext-io-agentic-access
  summary_line: 31 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api-app.postnext.io
  baseurl_source: declared
  description: Identity and account state
  name: PostNext Account API
  slug: postnext-io-account-api
- baseURL: https://api-app.postnext.io
  baseurl_source: declared
  description: Performance metrics
  name: PostNext Analytics API
  slug: postnext-io-analytics-api
- baseURL: https://api-app.postnext.io
  baseurl_source: declared
  description: Connected social channels
  name: PostNext Connections API
  slug: postnext-io-connections-api
- baseURL: https://api-app.postnext.io
  baseurl_source: declared
  description: Upload and manage media assets
  name: PostNext Media API
  slug: postnext-io-media-api
- baseURL: https://api-app.postnext.io
  baseurl_source: declared
  description: Create, schedule, publish and manage posts
  name: PostNext Posts API
  slug: postnext-io-posts-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/postnext-io/capabilities/postnext-io-capability-edges.yml
  title: PostNext Business Capability Map
  type: CapabilityMap
  url: capabilities/postnext-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postnext.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postnext.io/privacy
- group: agent
  href: https://artifacts.apis.io/postnext-io/agentic-access/postnext-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/postnext-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/postnext-io/plans/postnext-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postnext-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postnext-io/rules/postnext-io-rules.yml
  title: ''
  type: Spectral
  url: rules/postnext-io-rules.yml
- group: design
  href: https://artifacts.apis.io/postnext-io/json-ld/postnext-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postnext-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/postnext-io/vocabulary/postnext-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postnext-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postnext-io/data-model/postnext-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postnext-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/postnext-io/authentication/postnext-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/postnext-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/postnext-io/errors/postnext-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postnext-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/postnext-io/conformance/postnext-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postnext-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postnext-io/llms/postnext-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postnext-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/postnext-io/well-known/postnext-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postnext-io-security.txt
- group: auth
  href: https://artifacts.apis.io/postnext-io/well-known/postnext-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postnext-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/postnext-io/well-known/postnext-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postnext-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/postnext-io/hosts/postnext-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postnext-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/postnext-io/vendors/postnext-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postnext-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://postnext.io/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://postnext.io/developers
- group: company
  title: ''
  type: Blog
  url: https://postnext.io/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://postnext.io/docs/guides
- group: docs
  title: ''
  type: APIReference
  url: https://postnext.io/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/postnext-io/security/postnext-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postnext-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postnext-io/security/postnext-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postnext-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postnext.io/
- group: docs
  title: ''
  type: Documentation
  url: https://postnext.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://postnext.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://postnext.io/signup?plan=free&source=header
created: '2026-11-21'
description: PostNext is an AI‑enhanced social media scheduling platform that lets users create, plan and publish posts across multiple channels such as Instagram, TikTok, LinkedIn, X (Twitter), YouTube, Bluesky and more. It offers a visual calendar, AI‑generated captions, automation, team collaboration, brand profiles and a MCP server for AI agents like Claude, ChatGPT, Codex and Gemini to schedule content programmatically. Free trials and tiered paid plans are available for creators, businesses and agencies.
image: https://postnext.io/img/og/v1/en/home.jpg?v=bbf8c19079
json_schemas:
- name: Asset
  property_count: 15
  slug: postnext-io-asset
- name: BestTimeResult
  property_count: 6
  slug: postnext-io-best-time-result
- name: CreatePostRequest
  property_count: 9
  slug: postnext-io-create-post-request
- name: PostGroup
  property_count: 15
  slug: postnext-io-post-group
- name: PublishEnvelope
  property_count: 2
  slug: postnext-io-publish-envelope
- name: PublishResultRow
  property_count: 9
  slug: postnext-io-publish-result-row
jsonld:
- class_count: 33
  name: Postnext Io Context
  property_count: 104
  slug: postnext-io-context
layout: provider
modified: '2026-11-21'
name: PostNext
nav: Providers
network: true
overview: 'PostNext publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Analytics API, Connections API, and 2 more. Tagged areas include Company, Social Media, Artificial Intelligence, Scheduling, and Automation.


  The PostNext catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostNext''s developer surface includes authentication, engineering blog, getting-started guide, API reference, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: PostNext Plans Pricing
  plan_count: 4
  slug: postnext-io-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PostNext API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 4
  slug: postnext-io-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PostNext Authentication
  slug: postnext-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PostNext Domain Security
  slug: postnext-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PostNext Vulnerability Disclosure
  slug: postnext-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postnext-io
tags:
- Company
- Social Media
- Artificial Intelligence
- Scheduling
- Automation
website: https://postnext.io/
---
