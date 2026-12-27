---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    operation_distinctiveness: false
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Lucerna Noetica e‑commerce platform, as documented at the developer portal.
  name: Lucerna Noetica API
  slug: lucerna-noetica-api
- baseURL: https://platform.lucernanoetica.com
  baseurl_source: declared
  description: 'Lucerna Noetica API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Lucerna Noetica API
  slug: lucernanoetica-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/lucernanoetica-com/plans/lucernanoetica-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucernanoetica-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lucernanoetica-com/rules/lucernanoetica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lucernanoetica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lucernanoetica-com/json-ld/lucernanoetica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lucernanoetica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lucernanoetica-com/vocabulary/lucernanoetica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lucernanoetica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lucernanoetica-com/data-model/lucernanoetica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lucernanoetica-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lucernanoetica-com/authentication/lucernanoetica-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucernanoetica-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lucernanoetica-com/conformance/lucernanoetica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucernanoetica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lucernanoetica-com/llms/lucernanoetica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucernanoetica-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lucernanoetica-com/well-known/lucernanoetica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucernanoetica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lucernanoetica-com/hosts/lucernanoetica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucernanoetica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucernanoetica-com/vendors/lucernanoetica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucernanoetica-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://lucernanoetica.com/login
- group: auth
  href: https://artifacts.apis.io/lucernanoetica-com/security/lucernanoetica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucernanoetica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucernanoetica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lucernanoetica.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://lucernanoetica.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lucernanoetica.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lucernanoetica.com/privacy
- group: auth
  href: https://artifacts.apis.io/lucernanoetica-com/security/lucernanoetica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucernanoetica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lucernanoetica.com/
created: '2026-11-17'
description: Lucerna Noetica provides an AI‑agent powered online shop builder that lets creators, freelancers, and businesses launch fully functional e‑commerce stores quickly. Users can sell products, accept bookings, memberships, digital downloads, and crypto payments, all managed through a single dashboard. The platform offers custom domain support, AI‑driven design, analytics, and integration with existing workflows, targeting makers, artists, consultants, and agencies.
image: https://lucernanoetica.com/og/lucerna-og-1200x630.jpg
json_schemas:
- name: PostV1McpRequest
  property_count: 3
  slug: lucernanoetica-com-post-v1-mcp-request
- name: PostV1TSlugRequest
  property_count: 1
  slug: lucernanoetica-com-post-v1-tslug-request
jsonld:
- class_count: 2
  name: Lucernanoetica Com Context
  property_count: 4
  slug: lucernanoetica-com-context
layout: provider
modified: '2026-11-17'
name: Lucerna Noetica
nav: Providers
network: true
overview: 'Lucerna Noetica is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Artificial Intelligence, Online Shop, and Platform.


  The Lucerna Noetica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lucerna Noetica''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Lucerna Noetica Plans Pricing
  plan_count: 1
  slug: lucernanoetica-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lucerna Noetica API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: lucernanoetica-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.36
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucernanoetica-com/lucernanoetica-com-2026-12-08T225450.png
security:
- kind: authentication
  name: Lucerna Noetica Authentication
  slug: lucernanoetica-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lucerna Noetica Domain Security
  slug: lucernanoetica-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lucernanoetica-com
tags:
- Company
- E-Commerce
- Artificial Intelligence
- Online Shop
- Platform
website: https://lucernanoetica.com/
---
