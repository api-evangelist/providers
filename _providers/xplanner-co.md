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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.xplanner.co
  baseurl_source: declared
  description: XPlanner API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: XPlanner API
  slug: xplanner-co-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/xplanner-co/capabilities/xplanner-co-capability-edges.yml
  title: XPlanner Business Capability Map
  type: CapabilityMap
  url: capabilities/xplanner-co-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/xplanner-co/rate-limits/xplanner-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xplanner-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xplanner-co/plans/xplanner-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xplanner-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/rules/xplanner-co-rules.yml
  title: ''
  type: Spectral
  url: rules/xplanner-co-rules.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/json-ld/xplanner-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xplanner-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/xplanner-co/vocabulary/xplanner-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xplanner-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/data-model/xplanner-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xplanner-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/conventions/xplanner-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xplanner-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/conventions/xplanner-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xplanner-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xplanner-co/authentication/xplanner-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xplanner-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/xplanner-co/conformance/xplanner-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xplanner-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xplanner-co/llms/xplanner-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xplanner-co-llms.txt
- group: other
  href: https://artifacts.apis.io/xplanner-co/hosts/xplanner-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xplanner-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/xplanner-co/vendors/xplanner-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xplanner-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xplanner.co/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xplanner.co/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://xplanner.co/en/pricing
- group: start
  title: ''
  type: Login
  url: https://xplanner.co/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://xplanner.co/en/docs/api/v1/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://xplanner.co/en/docs/api/v1/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://xplanner.co/en/docs/app/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.xplanner.co/
- group: auth
  href: https://artifacts.apis.io/xplanner-co/security/xplanner-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xplanner-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xplanner.co/
created: '2026-11-28'
description: XPlanner provides an AI‑native content workspace that lets users plan, create and publish posts across multiple social platforms such as X (Twitter), LinkedIn, Threads, Facebook, Instagram and YouTube Shorts. The platform integrates large language models like Claude, ChatGPT and Codex to generate and schedule content, offering a unified dashboard, collaboration tools, and analytics for social media teams.
image: https://xplanner.co/img/xplanner-dashboard-preview.webp
json_schemas:
- name: GetAccountsResponse
  property_count: 24
  slug: xplanner-co-get-accounts-response
- name: GetMeResponse
  property_count: 24
  slug: xplanner-co-get-me-response
- name: GetUsageResponse
  property_count: 4
  slug: xplanner-co-get-usage-response
- name: PatchPostsIdRequest
  property_count: 3
  slug: xplanner-co-patch-posts-id-request
- name: PostMediaAssetsUploadUrlRequest
  property_count: 3
  slug: xplanner-co-post-media-assets-upload-url-request
- name: PostPostsRequest
  property_count: 6
  slug: xplanner-co-post-posts-request
jsonld:
- class_count: 8
  name: Xplanner Co Context
  property_count: 58
  slug: xplanner-co-context
layout: provider
modified: '2026-11-28'
name: XPlanner
nav: Providers
network: true
overview: 'XPlanner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Content Planning, Automation, and Collaboration.


  The XPlanner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XPlanner''s developer surface includes authentication, pricing, changelog, API reference, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: XPlanner Plans Pricing
  plan_count: 2
  slug: xplanner-co-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 6
  name: XPlanner Rate Limits
  slug: xplanner-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: XPlanner API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: xplanner-co-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 39.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: XPlanner Authentication
  slug: xplanner-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: XPlanner Domain Security
  slug: xplanner-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xplanner-co
tags:
- Artificial Intelligence
- Social Media
- Content Planning
- Automation
- Collaboration
website: https://xplanner.co/
---
