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
  score: 36.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OneTapVote API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: OneTapVote API
  slug: onetapvote-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/onetapvote-com/plans/onetapvote-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onetapvote-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onetapvote-com/rules/onetapvote-com-rules.yml
  title: ''
  type: Spectral
  url: rules/onetapvote-com-rules.yml
- group: design
  href: https://artifacts.apis.io/onetapvote-com/json-ld/onetapvote-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onetapvote-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/onetapvote-com/vocabulary/onetapvote-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onetapvote-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onetapvote-com/data-model/onetapvote-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onetapvote-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/onetapvote-com/changelog/onetapvote-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onetapvote-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/onetapvote-com/authentication/onetapvote-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onetapvote-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/onetapvote-com/conformance/onetapvote-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onetapvote-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onetapvote-com/llms/onetapvote-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onetapvote-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/onetapvote-com/well-known/onetapvote-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onetapvote-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/onetapvote-com/hosts/onetapvote-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onetapvote-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onetapvote-com/vendors/onetapvote-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onetapvote-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onetapvote.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onetapvote.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://onetapvote.com/pricing
- group: start
  title: ''
  type: Login
  url: https://onetapvote.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://onetapvote.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://onetapvote.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://onetapvote.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://onetapvote.com/feedback-flow/use-cases/saas-onboarding-feedback
- group: auth
  href: https://artifacts.apis.io/onetapvote-com/security/onetapvote-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onetapvote-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onetapvote.com/
coverage:
  checked: '2026-11-20'
  detail: API documentation at https://onetapvote.com/docs/api returns HTML but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://onetapvote.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OneTapVote provides a simple one‑tap rating system for local businesses to collect Google reviews and instant polls for any audience. It offers free tools like a Google review link generator, QR code generator, and NPS calculator, while its API lets developers create and read polls programmatically. The service targets businesses that rely on Google ratings and anyone needing quick feedback, offering a free tier and paid plans with higher limits.
image: https://onetapvote.com/opengraph-image
json_schemas:
- name: GetPollsIdResponse
  property_count: 14
  slug: onetapvote-com-get-polls-id-response
- name: GetPollsResponse
  property_count: 9
  slug: onetapvote-com-get-polls-response
- name: GetStatsResponse
  property_count: 11
  slug: onetapvote-com-get-stats-response
- name: PostApiV1PollsRequest
  property_count: 5
  slug: onetapvote-com-post-api-v1-polls-request
- name: PostApiV1PollsResponse
  property_count: 1
  slug: onetapvote-com-post-api-v1-polls-response
- name: PostPollsRequest
  property_count: 8
  slug: onetapvote-com-post-polls-request
jsonld:
- class_count: 7
  name: Onetapvote Com Context
  property_count: 31
  slug: onetapvote-com-context
layout: provider
modified: '2026-11-19'
name: OneTapVote
nav: Providers
network: true
overview: 'OneTapVote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reviews, Polls, Google, and Software-as-a-Service.


  The OneTapVote catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OneTapVote''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, and 16 more developer resources.'
plans:
- name: OneTapVote Plans Pricing
  plan_count: 3
  slug: onetapvote-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: OneTapVote API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: onetapvote-com-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 38.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
security:
- kind: authentication
  name: OneTapVote Authentication
  slug: onetapvote-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OneTapVote Domain Security
  slug: onetapvote-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onetapvote-com
tags:
- Company
- Reviews
- Polls
- Google
- Software-as-a-Service
website: https://onetapvote.com/
---
