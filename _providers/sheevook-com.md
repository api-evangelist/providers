---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Sheevook Agentic Access
  operation_count: 14
  slug: sheevook-com-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: What the key is.
  name: Sheevook Account API
  slug: sheevook-com-account-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: How published posts performed, each figure labelled input, output or outcome.
  name: Sheevook Analytics API
  slug: sheevook-com-analytics-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: Master copy and its per-platform versions.
  name: Sheevook Content API
  slug: sheevook-com-content-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: The comments, mentions and messages Sheevook has pulled in. Read only.
  name: Sheevook Inbox API
  slug: sheevook-com-inbox-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: Bring in images by address, or send an image or video file in parts.
  name: Sheevook Media API
  slug: sheevook-com-media-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: What was published, is scheduled, or failed.
  name: Sheevook Posts API
  slug: sheevook-com-posts-api
- baseURL: https://sheevook.com/api/v1
  baseurl_source: declared
  description: Be told when a post goes live, fails, is scheduled or waits for a person, and when a piece is created, sent for approval or approved.
  name: Sheevook Webhooks API
  slug: sheevook-com-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Sheevook Com Webhooks
  slug: sheevook-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sheevook-com/agentic-access/sheevook-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sheevook-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sheevook-com/plans/sheevook-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sheevook-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/rules/sheevook-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sheevook-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/json-ld/sheevook-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sheevook-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sheevook-com/vocabulary/sheevook-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sheevook-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sheevook-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/asyncapi/sheevook-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sheevook-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/data-model/sheevook-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sheevook-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/conventions/sheevook-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sheevook-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/conventions/sheevook-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sheevook-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/errors/sheevook-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sheevook-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sheevook-com/conformance/sheevook-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sheevook-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sheevook-com/llms/sheevook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sheevook-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sheevook-com/well-known/sheevook-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sheevook-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sheevook-com/well-known/sheevook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sheevook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sheevook-com/hosts/sheevook-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sheevook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sheevook-com/vendors/sheevook-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sheevook-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://sheevook.com/security
- group: start
  title: ''
  type: Login
  url: https://sheevook.com/login
- group: company
  title: ''
  type: Blog
  url: https://sheevook.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sheevook.com/blog/cheapest-social-media-scheduler
- group: auth
  href: https://artifacts.apis.io/sheevook-com/authentication/sheevook-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sheevook-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sheevook-com/security/sheevook-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sheevook-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sheevook-com/security/sheevook-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sheevook-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sheevook-com/security/sheevook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheevook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sheevook.com
- group: docs
  title: ''
  type: Documentation
  url: https://sheevook.com/developers/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sheevook.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sheevook.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://sheevook.com/pricing
created: '2026-12-22'
description: Sheevook provides a social media publishing platform that enables local businesses, health and beauty practices, and shops to create, schedule, and publish posts across 27 social platforms from a single interface. Users can draft content, customize it for each network, approve posts, and track engagement metrics such as calls, messages, and likes. The service offers tiered pricing plans for individual brands, growing businesses, and scale enterprises, with AI‑generated post suggestions and analytics to optimize outreach.
image: https://sheevook.com/opengraph-image?9d7d99a97417d9bd
json_schemas:
- name: Analytics
  property_count: 7
  slug: sheevook-com-analytics
- name: CreateDraft
  property_count: 4
  slug: sheevook-com-create-draft
- name: ImportMedia
  property_count: 8
  slug: sheevook-com-import-media
- name: InboxItem
  property_count: 11
  slug: sheevook-com-inbox-item
- name: MediaAsset
  property_count: 10
  slug: sheevook-com-media-asset
- name: ScheduleRequested
  property_count: 4
  slug: sheevook-com-schedule-requested
jsonld:
- class_count: 23
  name: Sheevook Com Context
  property_count: 75
  slug: sheevook-com-context
layout: provider
modified: '2026-12-22'
name: Sheevook
nav: Providers
network: true
overview: 'Sheevook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analytics API, Content API, and 4 more. Tagged areas include Social Media, Marketing, Software-as-a-Service, Publishing, and Automation.


  The Sheevook catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sheevook''s developer surface includes engineering blog, getting-started guide, authentication, documentation, pricing, and 25 more developer resources.'
plans:
- name: Sheevook Plans Pricing
  plan_count: 6
  slug: sheevook-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Sheevook API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 9
  slug: sheevook-com-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.96
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sheevook Authentication
  slug: sheevook-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sheevook Domain Security
  slug: sheevook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sheevook Vulnerability Disclosure
  slug: sheevook-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sheevook Trust Center
  slug: sheevook-com-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: sheevook-com-media-upload
  slug: sheevook-com-media-upload
  url: https://artifacts.apis.io/sheevook-com/skills/sheevook-com-media-upload.md
- name: sheevook-com-publish-content
  slug: sheevook-com-publish-content
  url: https://artifacts.apis.io/sheevook-com/skills/sheevook-com-publish-content.md
slug: sheevook-com
tags:
- Social Media
- Marketing
- Software-as-a-Service
- Publishing
- Automation
website: https://sheevook.com
---
