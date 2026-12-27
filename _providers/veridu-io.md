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
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Veridu Agentic Access
  operation_count: 10
  slug: veridu-io-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.veridu.io
  baseurl_source: declared
  description: The Account API from Veridu, for account.
  name: Veridu Account API
  slug: veridu-io-account-api
- baseURL: https://api.veridu.io
  baseurl_source: declared
  description: The Auth API from Veridu, for auth.
  name: Veridu Auth API
  slug: veridu-io-auth-api
- baseURL: https://api.veridu.io
  baseurl_source: declared
  description: The Health API from Veridu, for health.
  name: Veridu Health API
  slug: veridu-io-health-api
- baseURL: https://api.veridu.io
  baseurl_source: declared
  description: The Reviews API from Veridu, for reviews.
  name: Veridu Reviews API
  slug: veridu-io-reviews-api
- baseURL: https://api.veridu.io
  baseurl_source: declared
  description: The Status API from Veridu, for status.
  name: Veridu Status API
  slug: veridu-io-status-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/veridu-io/capabilities/veridu-io-capability-edges.yml
  title: Veridu Business Capability Map
  type: CapabilityMap
  url: capabilities/veridu-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/veridu-io/agentic-access/veridu-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/veridu-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/veridu-io/plans/veridu-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veridu-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/veridu-io/rules/veridu-io-rules.yml
  title: ''
  type: Spectral
  url: rules/veridu-io-rules.yml
- group: design
  href: https://artifacts.apis.io/veridu-io/json-ld/veridu-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/veridu-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/veridu-io/vocabulary/veridu-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/veridu-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/veridu-io/data-model/veridu-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/veridu-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/veridu-io/errors/veridu-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/veridu-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/veridu-io/conformance/veridu-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veridu-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veridu-io/llms/veridu-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veridu-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/veridu-io/well-known/veridu-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veridu-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/veridu-io/hosts/veridu-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veridu-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/veridu-io/vendors/veridu-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veridu-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://veridu.io/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://veridu.io/status
- group: auth
  title: ''
  type: Security
  url: https://veridu.io/security
- group: start
  title: ''
  type: Login
  url: https://veridu.io/signin
- group: docs
  title: ''
  type: APIReference
  url: https://veridu.io/docs/
- group: auth
  href: https://artifacts.apis.io/veridu-io/authentication/veridu-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/veridu-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/veridu-io/security/veridu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veridu-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veridu.io/
- group: docs
  title: ''
  type: Documentation
  url: https://veridu.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://veridu.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://veridu.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veridu.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veridu.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://veridu.io/contact
created: '2026-11-27'
description: Veridu provides AI‑assisted code review and change impact analysis for software development teams. It automatically reviews pull requests, highlights potential bugs, traces callers, and offers suggestions across multiple IDEs and platforms. The service offers up to 20 free reviews per month for public repositories and integrates with GitHub, GitLab, and Bitbucket. Veridu aims to improve code quality and reduce review bottlenecks by leveraging large language models to understand code context and impact.
image: https://veridu.io/og-cover.png
json_schemas:
- name: CreateReviewRequest
  property_count: 3
  slug: veridu-io-create-review-request
- name: Review
  property_count: 12
  slug: veridu-io-review
jsonld:
- class_count: 4
  name: Veridu Io Context
  property_count: 18
  slug: veridu-io-context
layout: provider
modified: '2026-11-27'
name: Veridu
nav: Providers
network: true
overview: 'Veridu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Auth API, Health API, and 2 more. Tagged areas include Artificial Intelligence, Code Review, Automation, Developer Tools, and Open Source.


  The Veridu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veridu''s developer surface includes API reference, authentication, documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Veridu Plans Pricing
  plan_count: 4
  slug: veridu-io-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Veridu API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: veridu-io-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.19
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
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
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Veridu Authentication
  slug: veridu-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Veridu Domain Security
  slug: veridu-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veridu-io
tags:
- Artificial Intelligence
- Code Review
- Automation
- Developer Tools
- Open Source
website: https://veridu.io/
---
