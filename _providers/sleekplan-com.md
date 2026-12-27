---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Sleekplan provides a REST API for managing posts, users, and feedback. Documentation is at the developer docs page.
  name: Sleekplan REST API
  slug: sleekplan-rest-api
- baseURL: https://api.sleekplan.com
  baseurl_source: declared
  description: 'Sleekplan API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sleekplan API
  slug: sleekplan-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Sleekplan Com Webhooks
  slug: sleekplan-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/sleekplan-com/capabilities/sleekplan-com-capability-edges.yml
  title: Sleekplan Business Capability Map
  type: CapabilityMap
  url: capabilities/sleekplan-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sleekplan-com/plans/sleekplan-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleekplan-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sleekplan-com/rules/sleekplan-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sleekplan-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sleekplan-com/json-ld/sleekplan-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sleekplan-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sleekplan-com/vocabulary/sleekplan-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sleekplan-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sleekplan-com/asyncapi/sleekplan-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sleekplan-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sleekplan-com/data-model/sleekplan-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleekplan-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sleekplan.com/
- group: auth
  href: https://artifacts.apis.io/sleekplan-com/authentication/sleekplan-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sleekplan-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sleekplan-com/conformance/sleekplan-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleekplan-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleekplan-com/llms/sleekplan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleekplan-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sleekplan-com/hosts/sleekplan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sleekplan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleekplan-com/vendors/sleekplan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sleekplan-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://sleekplan.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://sleekplan.com/roadmap
- group: operate
  title: ''
  type: ChangeLog
  url: https://sleekplan.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://sleekplan.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sleekplan.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://sleekplan.com/api-reference/post/list-posts
- group: auth
  href: https://artifacts.apis.io/sleekplan-com/security/sleekplan-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sleekplan-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sleekplan-com/security/sleekplan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleekplan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sleekplan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sleekplan.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sleekplan.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleekplan.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleekplan.com/privacy
created: '2026-11-24'
description: Sleekplan provides an AI‑powered customer feedback platform that helps businesses collect, analyze, and act on user insights. The service offers customizable surveys, real‑time sentiment analysis, and integration with popular tools to improve product decisions and enhance customer experience across web and mobile applications.
image: https://sleekplan.com/og-default.png
json_schemas:
- name: DeletePostPostidResponse
  property_count: 4
  slug: sleekplan-com-delete-post-postid-response
- name: GetPostsResponse
  property_count: 6
  slug: sleekplan-com-get-posts-response
- name: GetV1PostResponse
  property_count: 2
  slug: sleekplan-com-get-v1-post-response
- name: PostPostRequest
  property_count: 6
  slug: sleekplan-com-post-post-request
- name: PostV1PostResponse
  property_count: 2
  slug: sleekplan-com-post-v1-post-response
- name: PutV1PostPostidResponse
  property_count: 2
  slug: sleekplan-com-put-v1-post-postid-response
jsonld:
- class_count: 13
  name: Sleekplan Com Context
  property_count: 17
  slug: sleekplan-com-context
layout: provider
modified: '2026-11-24'
name: Sleekplan
nav: Providers
network: true
overview: 'Sleekplan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Feedback, Artificial Intelligence, Software-as-a-Service, Surveys, and Analytics.


  The Sleekplan catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sleekplan''s developer surface includes authentication, changelog, engineering blog, getting-started guide, API reference, documentation, pricing, and 19 more developer resources.'
plans:
- name: Sleekplan Plans Pricing
  plan_count: 4
  slug: sleekplan-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Sleekplan API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: sleekplan-com-rules
score:
  band: developing
  composite: 46.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 44.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.1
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
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sleekplan Authentication
  slug: sleekplan-com-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Sleekplan Domain Security
  slug: sleekplan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sleekplan Trust Center
  slug: sleekplan-com-trust-center
  summary_line: GDPR
slug: sleekplan-com
tags:
- Customer Feedback
- Artificial Intelligence
- Software-as-a-Service
- Surveys
- Analytics
website: https://sleekplan.com/
---
