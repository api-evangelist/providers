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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: What the Peak Answer MCP server does, what it reads and changes, how it authenticates, and every tool it exposes.
  name: Peak Answer MCP
  slug: peak-answer-mcp
- description: 'Peak Answer API as documented publicly: 97 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Peak Answer API
  slug: peakanswer-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/peakanswer-com/capabilities/peakanswer-com-capability-edges.yml
  title: Peak Answer Business Capability Map
  type: CapabilityMap
  url: capabilities/peakanswer-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/peakanswer-com/plans/peakanswer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peakanswer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/peakanswer-com/rules/peakanswer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/peakanswer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/peakanswer-com/json-ld/peakanswer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peakanswer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/peakanswer-com/vocabulary/peakanswer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peakanswer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/peakanswer-com/data-model/peakanswer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/peakanswer-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://peakanswer.com/privacy
- group: design
  href: https://artifacts.apis.io/peakanswer-com/conformance/peakanswer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peakanswer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/peakanswer-com/llms/peakanswer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peakanswer-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/peakanswer-com/well-known/peakanswer-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peakanswer-com-security.txt
- group: agent
  href: https://artifacts.apis.io/peakanswer-com/well-known/peakanswer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peakanswer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/peakanswer-com/hosts/peakanswer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peakanswer-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://peakanswer.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://peakanswer.com/docs/mcp
- group: auth
  href: https://artifacts.apis.io/peakanswer-com/security/peakanswer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peakanswer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peakanswer-com/security/peakanswer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peakanswer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peakanswer.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://peakanswer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://peakanswer.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://peakanswer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peakanswer.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://peakanswer.com/api/mcp
  - status: 200
    url: https://peakanswer.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Peak Answer provides AI‑driven Answer Engine Optimization (AEO) software that helps small‑business owners ensure their products are recommended by AI search engines like ChatGPT, Claude, Perplexity and Google AI. By continuously auditing AI recommendations and offering actionable fixes, the platform enables businesses to improve visibility without costly agencies. Features include AI visibility audits, structured‑data validation, SEO competitor analysis, and a suite of tools for tracking AI‑engine recommendations, all available via a free trial and subscription plans.
image: https://peakanswer.com/opengraph-image
json_schemas:
- name: PostApiV1AccountResponse
  property_count: 3
  slug: peakanswer-com-post-api-v1-account-response
- name: PostApiV1AnalyticsConnectionsRequest
  property_count: 4
  slug: peakanswer-com-post-api-v1-analytics-connections-request
- name: PostApiV1ChangesRequest
  property_count: 2
  slug: peakanswer-com-post-api-v1-changes-request
- name: PutApiV1ArticlesIdRequest
  property_count: 4
  slug: peakanswer-com-put-api-v1-articles-id-request
- name: PutApiV1ContentStyleRequest
  property_count: 7
  slug: peakanswer-com-put-api-v1-content-style-request
- name: PutApiV1PosthogConnectionRequest
  property_count: 3
  slug: peakanswer-com-put-api-v1-posthog-connection-request
jsonld:
- class_count: 32
  name: Peakanswer Com Context
  property_count: 42
  slug: peakanswer-com-context
layout: provider
modified: '2026-11-20'
name: Peak Answer
nav: Providers
network: true
overview: 'Peak Answer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Marketing, Small Business, and Answer Engine Optimization.


  The Peak Answer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peak Answer''s developer surface includes documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Peak Answer Plans Pricing
  plan_count: 4
  slug: peakanswer-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Peak Answer API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: peakanswer-com-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 33.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.32
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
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
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peak Answer Domain Security
  slug: peakanswer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Peak Answer Vulnerability Disclosure
  slug: peakanswer-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: peakanswer-com
tags:
- Artificial Intelligence
- SEO
- Marketing
- Small Business
- Answer Engine Optimization
website: https://peakanswer.com/
---
