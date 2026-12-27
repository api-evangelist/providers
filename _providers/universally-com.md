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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Universally translation platform, documented at https://universally.com/docs/
  name: Universally API
  slug: universally-api
- baseURL: https://translator.universally.com
  baseurl_source: declared
  description: Universally API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Universally API
  slug: universally-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/universally-com/capabilities/universally-com-capability-edges.yml
  title: Universally Business Capability Map
  type: CapabilityMap
  url: capabilities/universally-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/universally-com/plans/universally-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/universally-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/universally-com/rules/universally-com-rules.yml
  title: ''
  type: Spectral
  url: rules/universally-com-rules.yml
- group: design
  href: https://artifacts.apis.io/universally-com/json-ld/universally-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/universally-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/universally-com/vocabulary/universally-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/universally-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/universally-com/data-model/universally-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/universally-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/universally-com/authentication/universally-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/universally-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/universally-com/conformance/universally-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/universally-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/universally-com/llms/universally-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/universally-com-llms.txt
- group: other
  href: https://artifacts.apis.io/universally-com/hosts/universally-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/universally-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/universally-com/vendors/universally-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/universally-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://universally.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.universally.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.universally.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://universally.com/docs/why-is-my-site-not-showing-translations-after-setup/
- group: auth
  href: https://artifacts.apis.io/universally-com/security/universally-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universally-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://universally.com/
- group: docs
  title: ''
  type: Documentation
  url: https://universally.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://universally.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://universally.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://universally.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://universally.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://universally.com/contact/
created: '2026-11-27'
description: Universally provides an AI‑powered website translation platform that enables businesses to instantly translate and localize their sites into over 110 languages. The service supports popular CMS and static site platforms such as WordPress, Webflow, Squarespace, Astro, and more, offering real‑time updates, SEO‑friendly URLs, and GDPR‑compliant privacy controls. Universally aims to eliminate the need for costly plugins or translation agencies, delivering scalable multilingual experiences with a single line of code or sub‑domain mode.
image: https://universally.com/wp-content/uploads/2026/10/homepage-facebook.png
json_schemas:
- name: GetHealthResponse
  property_count: 4
  slug: universally-com-get-health-response
- name: PostUniversallyRevalidateRequest
  property_count: 4
  slug: universally-com-post-universally-revalidate-request
- name: PostUniversallyRevalidateResponse
  property_count: 2
  slug: universally-com-post-universally-revalidate-response
- name: PostV1TranslateRequest
  property_count: 4
  slug: universally-com-post-v1-translate-request
- name: PostV1TranslateResponse
  property_count: 4
  slug: universally-com-post-v1-translate-response
- name: PostV1TranslateStringsResponse
  property_count: 4
  slug: universally-com-post-v1-translate-strings-response
jsonld:
- class_count: 9
  name: Universally Com Context
  property_count: 18
  slug: universally-com-context
layout: provider
modified: '2026-11-27'
name: Universally
nav: Providers
network: true
overview: 'Universally is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Translation, Multilingual, SEO, and Software-as-a-Service.


  The Universally catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Universally''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Universally Plans Pricing
  plan_count: 7
  slug: universally-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Universally API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: universally-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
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
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
  name: Universally Authentication
  slug: universally-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Universally Domain Security
  slug: universally-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: universally-com
tags:
- Artificial Intelligence
- Translation
- Multilingual
- SEO
- Software-as-a-Service
website: https://universally.com/
---
