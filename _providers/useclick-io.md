---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for URL shortening, link-in-bio pages, and analytics.
  name: UseClick API
  slug: useclick-api
- baseURL: https://useclick.io
  baseurl_source: declared
  description: UseClick API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UseClick API
  slug: useclick-io-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/useclick-io/plans/useclick-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useclick-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/useclick-io/rules/useclick-io-rules.yml
  title: ''
  type: Spectral
  url: rules/useclick-io-rules.yml
- group: design
  href: https://artifacts.apis.io/useclick-io/json-ld/useclick-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useclick-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/useclick-io/vocabulary/useclick-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useclick-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/useclick-io/data-model/useclick-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useclick-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://useclick.io/report
- group: auth
  href: https://artifacts.apis.io/useclick-io/authentication/useclick-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useclick-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/useclick-io/conformance/useclick-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useclick-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useclick-io/llms/useclick-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useclick-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/useclick-io/well-known/useclick-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/useclick-io-security.txt
- group: agent
  href: https://artifacts.apis.io/useclick-io/well-known/useclick-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useclick-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/useclick-io/hosts/useclick-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useclick-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/useclick-io/vendors/useclick-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useclick-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/useclick-io/security/useclick-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/useclick-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/useclick-io/security/useclick-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useclick-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useclick.io/
- group: docs
  title: ''
  type: Documentation
  url: https://useclick.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://useclick.io/docs/api
- group: company
  title: ''
  type: Blog
  url: https://useclick.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://useclick.io/register
- group: start
  title: ''
  type: Login
  url: https://useclick.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://useclick.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useclick.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useclick.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://useclick.io/register
coverage:
  checked: '2026-11-27'
  detail: API documentation at https://useclick.io/docs/api is a JavaScript‑rendered site with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://useclick.io/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: UseClick provides a URL shortener, link-in-bio pages, and cookieless analytics platform. It enables users to create short, branded links, manage link campaigns, track analytics, and embed bio pages without cookies, complying with GDPR. The service offers customizable domains, QR codes, and data export features for marketers and creators.
image: https://useclick.io/og-image.png
json_schemas:
- name: GetApiAnalyticsBotSignaturesResponse
  property_count: 1
  slug: useclick-io-get-api-analytics-bot-signatures-response
- name: PostApiAnalyticsServerHitRequest
  property_count: 5
  slug: useclick-io-post-api-analytics-server-hit-request
- name: PostApiV1LinksResponse
  property_count: 2
  slug: useclick-io-post-api-v1-links-response
- name: PostApiV1LinksSlugGeoTargetsRequest
  property_count: 2
  slug: useclick-io-post-api-v1-links-slug-geo-targets-request
- name: PostSecretContentRequest
  property_count: 3
  slug: useclick-io-post-secret-content-request
- name: PostV1MessagesRequest
  property_count: 4
  slug: useclick-io-post-v1-messages-request
jsonld:
- class_count: 17
  name: Useclick Io Context
  property_count: 18
  slug: useclick-io-context
layout: provider
modified: '2026-11-27'
name: UseClick
nav: Providers
network: true
overview: 'UseClick is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, URL Shorteners, Link-in-bio, Cookieless Analytics, and Marketing.


  The UseClick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UseClick''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, pricing, signup flow, and 18 more developer resources.'
plans:
- name: UseClick Plans Pricing
  plan_count: 5
  slug: useclick-io-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: UseClick API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: useclick-io-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 40.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UseClick Authentication
  slug: useclick-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UseClick Domain Security
  slug: useclick-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: UseClick Vulnerability Disclosure
  slug: useclick-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: useclick-io
tags:
- Company
- URL Shorteners
- Link-in-bio
- Cookieless Analytics
- Marketing
website: https://useclick.io/
---
