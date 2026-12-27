---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for scheduling and managing social media posts
  name: PostPlanify API
  slug: postplanify-api
- baseURL: https://api.postplanify.com/api/v1
  baseurl_source: declared
  description: The PostPlanify API lets you schedule and manage social media posts across all major platforms programmatically. Use it to build custom integrations, automate your publishing workflows, or connect Pos
  name: PostPlanify API API
  slug: postplanify-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/postplanify-com/rules/postplanify-com-rules.yml
  title: ''
  type: Spectral
  url: rules/postplanify-com-rules.yml
- group: design
  href: https://artifacts.apis.io/postplanify-com/json-ld/postplanify-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postplanify-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/postplanify-com/vocabulary/postplanify-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postplanify-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postplanify-com/conformance/postplanify-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postplanify-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/postplanify-com/data-model/postplanify-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postplanify-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/postplanify-com/errors/postplanify-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/postplanify-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/postplanify-com/llms/postplanify-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postplanify-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/postplanify-com/mcp/postplanify-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/postplanify-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/postplanify-com/well-known/postplanify-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postplanify-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/postplanify-com/well-known/postplanify-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postplanify-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postplanify-com/hosts/postplanify-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postplanify-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postplanify-com/vendors/postplanify-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postplanify-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://postplanify.com/signup?show_first_signup_message=true
- group: auth
  title: ''
  type: Security
  url: https://postplanify.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://postplanify.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://postplanify.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PostPlanify
- group: auth
  href: https://artifacts.apis.io/postplanify-com/security/postplanify-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postplanify-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postplanify-com/security/postplanify-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postplanify-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postplanify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://postplanify.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://postplanify.com/mcp/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://postplanify.com/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://postplanify.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postplanify.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postplanify.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://help.postplanify.com/en/
- group: company
  title: ''
  type: Blog
  url: https://postplanify.com/blog
created: '2026-11-21'
description: PostPlanify is a social media management platform that enables marketing agencies, in‑house teams, and multi‑brand businesses to plan, approve, schedule, publish, and report on posts across ten major social networks. It offers unlimited users per workspace, white‑labeling, AI‑assistant features, bulk scheduling, analytics, and API/MCP access for custom integrations. The service provides a 14‑day free trial, pay‑per‑workspace pricing, and supports platforms including Instagram, Facebook, LinkedIn, X (Twitter), YouTube, Threads, Pinterest, Google Business, TikTok, and Bluesky.
image: https://postplanify.com/postplanify-og-image.png
json_schemas:
- name: Comment
  property_count: 18
  slug: postplanify-com-comment
- name: Conversation
  property_count: 15
  slug: postplanify-com-conversation
- name: CreatePostRequest
  property_count: 15
  slug: postplanify-com-create-post-request
- name: EditPostRequest
  property_count: 10
  slug: postplanify-com-edit-post-request
- name: Message
  property_count: 8
  slug: postplanify-com-message
- name: Post
  property_count: 19
  slug: postplanify-com-post
jsonld:
- class_count: 27
  name: Postplanify Com Context
  property_count: 113
  slug: postplanify-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.postplanify.com.
  name: PostPlanify MCP Server
  slug: postplanify-com-mcp-yml
modified: '2026-11-21'
name: PostPlanify
nav: Providers
network: true
overview: 'PostPlanify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Social Media, Marketing, Software-as-a-Service, and Automation.


  The PostPlanify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostPlanify''s developer surface includes signup flow, changelog, documentation, API reference, getting-started guide, pricing, support, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: PostPlanify API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 7
  slug: postplanify-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 34.9
    discoverability: 78.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PostPlanify Domain Security
  slug: postplanify-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: PostPlanify Vulnerability Disclosure
  slug: postplanify-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: postplanify-com
tags:
- Social Media
- Marketing
- Software-as-a-Service
- Automation
website: https://postplanify.com/
---
