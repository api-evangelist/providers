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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sociality.io
  baseurl_source: declared
  description: 'Sociality.io API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sociality.io API
  slug: sociality-io-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/sociality-io/plans/sociality-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sociality-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sociality-io/rules/sociality-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sociality-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sociality-io/json-ld/sociality-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sociality-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sociality-io/vocabulary/sociality-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sociality-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sociality-io/data-model/sociality-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sociality-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sociality-io/authentication/sociality-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sociality-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sociality-io/conformance/sociality-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sociality-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sociality-io/llms/sociality-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sociality-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sociality-io/well-known/sociality-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sociality-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sociality-io/hosts/sociality-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sociality-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sociality-io/vendors/sociality-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sociality-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sociality.io/
- group: auth
  title: ''
  type: Security
  url: https://sociality.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://sociality.io/whats-new
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sociality.io\
- group: auth
  href: https://artifacts.apis.io/sociality-io/security/sociality-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sociality-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sociality-io/security/sociality-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sociality-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sociality.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sociality.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sociality.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sociality.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://sociality.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://sociality.io/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://sociality.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sociality.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sociality.io/privacy
coverage:
  checked: '2026-11-25'
  detail: API reference pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.sociality.io/reference/api-reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Sociality.io provides a social media management platform and a Machine‑Calling‑Protocol (MCP) that lets AI agents connect to social media data. The service offers dashboards, publishing tools, analytics, listening, competitor analysis, and integrations for Instagram, TikTok, Facebook and more. It targets agencies, enterprises, and small businesses, emphasizing AI‑driven insights and efficient tool‑calling across accounts.
image: https://sociality.io/images/pages/homepage/og-image.png
json_schemas:
- name: GetV1MentionsResponse
  property_count: 11
  slug: sociality-io-get-v1-mentions-response
- name: GetV1PostsIdResponse
  property_count: 11
  slug: sociality-io-get-v1-posts-id-response
- name: GetV1PostsResponse
  property_count: 11
  slug: sociality-io-get-v1-posts-response
- name: PostV1PostsRequest
  property_count: 7
  slug: sociality-io-post-v1-posts-request
- name: PostV1PostsResponse
  property_count: 11
  slug: sociality-io-post-v1-posts-response
- name: PutV1PostsIdResponse
  property_count: 11
  slug: sociality-io-put-v1-posts-id-response
jsonld:
- class_count: 9
  name: Sociality Io Context
  property_count: 28
  slug: sociality-io-context
layout: provider
modified: '2026-11-24'
name: Sociality.io
nav: Providers
network: true
overview: 'Sociality.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Artificial Intelligence, Marketing, Analytics, and Platform.


  The Sociality.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sociality.io''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, support, and 19 more developer resources.'
plans:
- name: Sociality.io Plans Pricing
  plan_count: 5
  slug: sociality-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Sociality.io API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: sociality-io-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 42.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sociality.io Authentication
  slug: sociality-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sociality.io Domain Security
  slug: sociality-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sociality.io Vulnerability Disclosure
  slug: sociality-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: sociality-io
tags:
- Social Media
- Artificial Intelligence
- Marketing
- Analytics
- Platform
- Company
website: https://sociality.io/
---
