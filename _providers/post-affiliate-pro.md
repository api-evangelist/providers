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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Post Affiliate Pro API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Post Affiliate Pro API
  slug: post-affiliate-pro-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/post-affiliate-pro/plans/post-affiliate-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/post-affiliate-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/post-affiliate-pro/rules/post-affiliate-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/post-affiliate-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/post-affiliate-pro/json-ld/post-affiliate-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/post-affiliate-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/post-affiliate-pro/vocabulary/post-affiliate-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/post-affiliate-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/post-affiliate-pro/data-model/post-affiliate-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/post-affiliate-pro-data-model.yml
- group: operate
  href: https://artifacts.apis.io/post-affiliate-pro/changelog/post-affiliate-pro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/post-affiliate-pro-changelog.yml
- group: design
  href: https://artifacts.apis.io/post-affiliate-pro/conformance/post-affiliate-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/post-affiliate-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/post-affiliate-pro/llms/post-affiliate-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/post-affiliate-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/post-affiliate-pro/hosts/post-affiliate-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/post-affiliate-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/post-affiliate-pro/vendors/post-affiliate-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/post-affiliate-pro-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postaffiliatepro.com/
- group: start
  title: ''
  type: Login
  url: https://www.postaffiliatepro.com/login/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.postaffiliatepro.com/
- group: auth
  href: https://artifacts.apis.io/post-affiliate-pro/security/post-affiliate-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/post-affiliate-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postaffiliatepro.com/
- group: company
  title: ''
  type: Blog
  url: https://www.postaffiliatepro.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postaffiliatepro.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postaffiliatepro.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postaffiliatepro.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite accessible documentation pages.
  evidence:
  - status: 200
    url: https://dev.postaffiliatepro.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Post Affiliate Pro provides a comprehensive affiliate marketing platform that enables businesses to create, manage, and track affiliate programs and networks. The SaaS solution offers tools for affiliate tracking, reporting, automation, and customizable templates, supporting both merchants and affiliates. With over 20 years in the industry, it serves thousands of brands worldwide, offering a 30‑day free trial, no setup fee, and 24/7 customer support.
image: https://images.postaffiliatepro.com/images/landing-pages/affiliate-program-hero-schema.png
json_schemas:
- name: PostPluginsDwollaDwollaPhpRequest
  property_count: 1
  slug: post-affiliate-pro-post-plugins-dwolla-dwolla-php-request
- name: PostPluginsEwayEwayPhpRequest
  property_count: 1
  slug: post-affiliate-pro-post-plugins-eway-eway-php-request
jsonld:
- class_count: 2
  name: Post Affiliate Pro Context
  property_count: 2
  slug: post-affiliate-pro-context
layout: provider
modified: '2026-11-16'
name: Post Affiliate Pro
nav: Providers
network: true
overview: 'Post Affiliate Pro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Affiliates, Marketing, Software-as-a-Service, Tracking, and Automation.


  The Post Affiliate Pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Post Affiliate Pro''s developer surface includes changelog, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Post Affiliate Pro Plans Pricing
  plan_count: 4
  slug: post-affiliate-pro-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Post Affiliate Pro API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: post-affiliate-pro-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 34.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.57
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: first-party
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
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Post Affiliate Pro Domain Security
  slug: post-affiliate-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: post-affiliate-pro
tags:
- Affiliates
- Marketing
- Software-as-a-Service
- Tracking
- Automation
- Company
website: https://www.postaffiliatepro.com/
---
