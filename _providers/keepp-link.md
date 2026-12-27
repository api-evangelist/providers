---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Keepp provides a free link‑in‑bio platform with API documented at the developer portal.
  name: Keepp API
  slug: api
- baseURL: https://api.keepp.link
  baseurl_source: declared
  description: 'Keepp API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Keepp API
  slug: keepp-link-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/keepp-link/plans/keepp-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keepp-link-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keepp-link/rules/keepp-link-rules.yml
  title: ''
  type: Spectral
  url: rules/keepp-link-rules.yml
- group: design
  href: https://artifacts.apis.io/keepp-link/json-ld/keepp-link-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keepp-link-context.jsonld
- group: design
  href: https://artifacts.apis.io/keepp-link/vocabulary/keepp-link-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keepp-link-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keepp-link/data-model/keepp-link-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keepp-link-data-model.yml
- group: design
  href: https://artifacts.apis.io/keepp-link/conformance/keepp-link-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keepp-link-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keepp-link/llms/keepp-link-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keepp-link-llms.txt
- group: agent
  href: https://artifacts.apis.io/keepp-link/well-known/keepp-link-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keepp-link-well-known.yml
- group: other
  href: https://artifacts.apis.io/keepp-link/hosts/keepp-link-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keepp-link-hosts.yml
- group: other
  href: https://artifacts.apis.io/keepp-link/vendors/keepp-link-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keepp-link-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keepp.link/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keepp.link/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keepp.link/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://keepp.link/press
- group: start
  title: ''
  type: Login
  url: https://keepp.link/login
- group: start
  title: ''
  type: GettingStarted
  url: https://keepp.link/blog/how-to/paths/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://keepp.link/developers
- group: company
  title: ''
  type: Blog
  url: https://keepp.link/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.keepp.link/
- group: auth
  href: https://artifacts.apis.io/keepp-link/security/keepp-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keepp-link-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keepp.link/
coverage:
  checked: '2026-11-13'
  detail: OpenAPI spec at https://api.keepp.link/openapi.json returns 401 Unauthorized, blocking access.
  evidence:
  - status: 401
    url: https://api.keepp.link/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-13'
description: Keepp provides a free link-in-bio platform that functions like a simple website. Users can sell products, take bookings, collect leads, and engage via chat, all from a single customizable page. It targets creators, businesses, and individuals seeking an easy online presence without code.
image: https://keepp.link/og/home.jpg
json_schemas:
- name: GetFormsResponse
  property_count: 3
  slug: keepp-link-get-forms-response
- name: GetPagesResponse
  property_count: 4
  slug: keepp-link-get-pages-response
- name: GetWellKnownOauthAuthorizationServerResponse
  property_count: 4
  slug: keepp-link-get-well-known-oauth-authorization-server-response
- name: PostHooksRequest
  property_count: 4
  slug: keepp-link-post-hooks-request
- name: PostOauthTokenRequest
  property_count: 6
  slug: keepp-link-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 3
  slug: keepp-link-post-oauth-token-response
jsonld:
- class_count: 15
  name: Keepp Link Context
  property_count: 33
  slug: keepp-link-context
layout: provider
modified: '2026-11-13'
name: Keepp
nav: Providers
network: true
overview: 'Keepp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Link-in-bio, No-Code, Creator Tools, E-Commerce, and Booking.


  The Keepp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keepp''s developer surface includes pricing, getting-started guide, engineering blog, documentation, and 17 more developer resources.'
plans:
- name: Keepp Plans Pricing
  plan_count: 3
  slug: keepp-link-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Keepp API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: keepp-link-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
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
    contract_quality: 27.6
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keepp-link/keepp-link-2026-12-08T222602.png
security:
- kind: domain-security
  name: Keepp Domain Security
  slug: keepp-link-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keepp-link
tags:
- Link-in-bio
- No-Code
- Creator Tools
- E-Commerce
- Booking
website: https://keepp.link/
---
