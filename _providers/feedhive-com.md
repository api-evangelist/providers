---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.feedhive.com
  baseurl_source: declared
  description: 'FeedHive API as documented publicly: 28 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeedHive API
  slug: feedhive-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Feedhive Com Webhooks
  slug: feedhive-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/feedhive-com/capabilities/feedhive-com-capability-edges.yml
  title: FeedHive Business Capability Map
  type: CapabilityMap
  url: capabilities/feedhive-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/feedhive-com/plans/feedhive-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feedhive-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feedhive-com/rules/feedhive-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feedhive-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feedhive-com/json-ld/feedhive-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedhive-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedhive-com/vocabulary/feedhive-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedhive-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedhive-com/asyncapi/feedhive-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/feedhive-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/feedhive-com/data-model/feedhive-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedhive-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/feedhive-com/cli/feedhive-com-cli.yml
  title: ''
  type: CLI
  url: cli/feedhive-com-cli.yml
- group: design
  href: https://artifacts.apis.io/feedhive-com/conformance/feedhive-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedhive-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedhive-com/llms/feedhive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feedhive-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feedhive-com/hosts/feedhive-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedhive-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/feedhive-com/packages/feedhive-com-packages.yml
  title: ''
  type: SDKs
  url: packages/feedhive-com-packages.yml
- group: build
  href: https://artifacts.apis.io/feedhive-com/packages/feedhive-com-packages.yml
  title: ''
  type: Packages
  url: packages/feedhive-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feedhive.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.feedhive.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.feedhive.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.feedhive.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.feedhive.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.feedhive.com/webhooks/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feedhive.com/connection-setup/setting-up-instagram-on-feedhive
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feedhive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FeedHive
- group: auth
  href: https://artifacts.apis.io/feedhive-com/security/feedhive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedhive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedhive.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/feedhive/ai-slop-detector
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/feedhive/feedhive-agent-tools
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.feedhive.com/mcp
  - status: 200
    url: https://feedhive.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: FeedHive is an AI‑powered social media management platform that helps founders and small teams create, schedule, and automate posts across multiple channels. It offers AI agents and workflows to streamline content creation, publishing, and performance tracking, positioning itself as a comprehensive automation solution for modern marketers.
image: https://www.feedhive.com/images/og-image.webp
json_schemas:
- name: GetAnalyticsPostsPostidResponse
  property_count: 18
  slug: feedhive-com-get-analytics-posts-postid-response
- name: PatchPlanSlotsIdRequest
  property_count: 9
  slug: feedhive-com-patch-plan-slots-id-request
- name: PatchPostsIdRequest
  property_count: 24
  slug: feedhive-com-patch-posts-id-request
- name: PostPlanAssignNextResponse
  property_count: 7
  slug: feedhive-com-post-plan-assign-next-response
- name: PostPlanSlotsRequest
  property_count: 9
  slug: feedhive-com-post-plan-slots-request
- name: PostPostsRequest
  property_count: 24
  slug: feedhive-com-post-posts-request
jsonld:
- class_count: 30
  name: Feedhive Com Context
  property_count: 55
  slug: feedhive-com-context
layout: provider
modified: '2026-11-07'
name: FeedHive
nav: Providers
network: true
overview: 'FeedHive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Automation, Marketing, and Software-as-a-Service.


  The FeedHive catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FeedHive''s developer surface includes CLI, signup flow, pricing, engineering blog, API reference, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: FeedHive Plans Pricing
  plan_count: 4
  slug: feedhive-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: FeedHive API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: feedhive-com-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 41.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 52.8
    discoverability: 73.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FeedHive Domain Security
  slug: feedhive-com-domain-security
  summary_line: TLSv1.3
slug: feedhive-com
tags:
- Social Media
- Artificial Intelligence
- Automation
- Marketing
- Software-as-a-Service
website: https://feedhive.com/
---
