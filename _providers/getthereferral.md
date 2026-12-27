---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://restapi.getthereferral.com
  baseurl_source: declared
  description: GetThe Referral API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: GetThe Referral API
  slug: getthereferral-api
artifact_total: 7
asyncapis:
- description: ''
  name: Getthereferral Webhooks
  slug: getthereferral-webhooks
common:
- group: other
  href: https://artifacts.apis.io/getthereferral/capabilities/getthereferral-capability-edges.yml
  title: GetThe Referral Business Capability Map
  type: CapabilityMap
  url: capabilities/getthereferral-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/getthereferral/rate-limits/getthereferral-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getthereferral-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/rules/getthereferral-rules.yml
  title: ''
  type: Spectral
  url: rules/getthereferral-rules.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/json-ld/getthereferral-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getthereferral-context.jsonld
- group: design
  href: https://artifacts.apis.io/getthereferral/vocabulary/getthereferral-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getthereferral-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/asyncapi/getthereferral-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getthereferral-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/data-model/getthereferral-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getthereferral-data-model.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/conventions/getthereferral-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getthereferral-conventions.yml
- group: design
  href: https://artifacts.apis.io/getthereferral/conformance/getthereferral-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getthereferral-conformance.yml
- group: other
  href: https://artifacts.apis.io/getthereferral/hosts/getthereferral-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getthereferral-hosts.yml
- group: other
  href: https://artifacts.apis.io/getthereferral/vendors/getthereferral-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getthereferral-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getthereferral.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getthereferral.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getthereferral.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.getthereferral.com/news
- group: start
  title: ''
  type: Login
  url: https://advocator.getthereferral.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.getthereferral.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getthereferral.com/docs/gtr/9pwl0dw6jw8m5-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getthereferral.com/
- group: auth
  href: https://artifacts.apis.io/getthereferral/security/getthereferral-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getthereferral-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getthereferral.com/
created: '2026-12-02'
description: GetThe Referral provides a white‑label referral and loyalty platform for home‑service businesses. Their SaaS solution enables contractors, remodelers, and other service providers to launch branded referral apps, track referrals, automate payouts, and integrate with CRM and payment systems. The company offers a suite of tools including referral‑app, sales‑rep app, ROI calculator, and a GTR wallet, all accessible via a public API documented online. Founded in San Diego, they serve enterprises across roofing, bathroom remodeling, kitchen remodeling, windows‑doors, and solar industries.
image: https://www.getthereferral.com/hubfs/roofing-lp-featured-1.jpg
json_schemas:
- name: PostV2AdvocatesRequest
  property_count: 24
  slug: getthereferral-post-v2-advocates-request
jsonld:
- class_count: 1
  name: Getthereferral Context
  property_count: 24
  slug: getthereferral-context
layout: provider
modified: '2026-12-02'
name: GetThe Referral
nav: Providers
network: true
overview: 'GetThe Referral is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Referral Software, Home Services, Contractors, Referral Management, and Customer Rewards.


  The GetThe Referral catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GetThe Referral''s developer surface includes engineering blog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 1
  name: GetThe Referral Rate Limits
  slug: getthereferral-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: GetThe Referral API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: getthereferral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.1
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getthereferral/getthereferral-2026-12-08T212228.png
security:
- kind: domain-security
  name: GetThe Referral Domain Security
  slug: getthereferral-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getthereferral
tags:
- Referral Software
- Home Services
- Contractors
- Referral Management
- Customer Rewards
- Mobile App
website: https://www.getthereferral.com/
---
