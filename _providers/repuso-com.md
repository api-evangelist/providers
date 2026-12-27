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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Repuso Agentic Access
  operation_count: 37
  slug: repuso-com-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: Test your API key.
  name: Repuso Connection API
  slug: repuso-com-connection-api
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: Connect and manage the review platforms (Google, Facebook, Yelp, Tripadvisor…) that reviews are collected from. Platforms connect in different ways - check `GET /profiles/types` for per-platform instr
  name: Repuso Profiles API
  slug: repuso-com-profiles-api
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: Properties group a account's review profiles (e.g. by location or rental unit). For historical reasons these are managed via the /groups endpoints and the group_id field on profile update.
  name: Repuso Properties API
  slug: repuso-com-properties-api
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: The same numbers the dashboard shows, ready for your own reporting.
  name: Repuso Reports API
  slug: repuso-com-reports-api
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: Read, create and curate the reviews of the account your API key belongs to. Approving a review publishes it to your widgets immediately.
  name: Repuso Reviews API
  slug: repuso-com-reviews-api
- baseURL: https://api.repuso.com/public/v1
  baseurl_source: declared
  description: 'Receive signed HTTP POST notifications when things happen in your account - no polling needed. Events fire for reviews collected from **any** connected platform. ### Events | Event | Fired when | |---'
  name: Repuso Webhooks API
  slug: repuso-com-webhooks-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/repuso-com/capabilities/repuso-com-capability-edges.yml
  title: Repuso Business Capability Map
  type: CapabilityMap
  url: capabilities/repuso-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/repuso-com/agentic-access/repuso-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/repuso-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/repuso-com/plans/repuso-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/repuso-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/rules/repuso-com-rules.yml
  title: ''
  type: Spectral
  url: rules/repuso-com-rules.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/json-ld/repuso-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/repuso-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/repuso-com/vocabulary/repuso-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/repuso-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/data-model/repuso-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/repuso-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/conventions/repuso-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/repuso-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/conventions/repuso-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/repuso-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/repuso-com/authentication/repuso-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/repuso-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/errors/repuso-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/repuso-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/repuso-com/conformance/repuso-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/repuso-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/repuso-com/llms/repuso-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/repuso-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/repuso-com/well-known/repuso-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/repuso-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/repuso-com/hosts/repuso-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/repuso-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/repuso-com/vendors/repuso-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/repuso-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://repuso.com/tags/Webhook/
- group: company
  title: ''
  type: Newsroom
  url: https://repuso.com/tags/Media/
- group: start
  title: ''
  type: GettingStarted
  url: https://repuso.com/developers/guides/
- group: auth
  href: https://artifacts.apis.io/repuso-com/security/repuso-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/repuso-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://repuso.com/
- group: docs
  title: ''
  type: Documentation
  url: https://repuso.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://repuso.com/developers/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://repuso.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://repuso.com/blog/
- group: operate
  title: ''
  type: Help
  url: https://repuso.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://repuso.com/developers/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://repuso.com/developers/privacy/
created: '2026-11-23'
description: Repuso provides reputation management software that helps businesses collect, showcase, and leverage customer reviews from over 50 platforms. Their widget solutions enable easy integration of reviews into websites, supporting AI-driven insights and white‑label options for agencies. The platform offers a free trial, no‑credit‑card signup, and extensive documentation for developers to access review data via APIs. Repuso aims to improve online reputation and drive growth through transparent customer feedback.
image: https://cdn.repuso.com/images/main-video.jpg
json_schemas:
- name: Profile
  property_count: 17
  slug: repuso-com-profile
- name: ProfileType
  property_count: 6
  slug: repuso-com-profile-type
- name: ReviewCreate
  property_count: 9
  slug: repuso-com-review-create
- name: ReviewList
  property_count: 6
  slug: repuso-com-review-list
- name: Review
  property_count: 20
  slug: repuso-com-review
- name: Webhook
  property_count: 8
  slug: repuso-com-webhook
jsonld:
- class_count: 11
  name: Repuso Com Context
  property_count: 62
  slug: repuso-com-context
layout: provider
modified: '2026-11-23'
name: Repuso
nav: Providers
network: true
overview: 'Repuso publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Connection API, Profiles API, Properties API, and 3 more. Tagged areas include Company, Reputation, Reviews, and Widgets.


  The Repuso catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Repuso''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Repuso Plans Pricing
  plan_count: 1
  slug: repuso-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Repuso API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 6
  slug: repuso-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 56.6
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Repuso Authentication
  slug: repuso-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Repuso Domain Security
  slug: repuso-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: repuso-com
tags:
- Company
- Reputation
- Reviews
- Widgets
website: https://repuso.com/
---
