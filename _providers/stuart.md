---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
- description: API for Stuart delivery platform, documented at the developer portal.
  name: Stuart API
  slug: stuart-api-2
- baseURL: https://api.sandbox.stuart.com
  baseurl_source: declared
  description: Stuart API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Stuart API
  slug: stuart-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/stuart/plans/stuart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stuart-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stuart/rules/stuart-rules.yml
  title: ''
  type: Spectral
  url: rules/stuart-rules.yml
- group: design
  href: https://artifacts.apis.io/stuart/vocabulary/stuart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stuart-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/stuart/authentication/stuart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stuart-authentication.yml
- group: design
  href: https://artifacts.apis.io/stuart/conformance/stuart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stuart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stuart/llms/stuart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stuart-llms.txt
- group: auth
  href: https://artifacts.apis.io/stuart/well-known/stuart-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stuart-help-security.txt
- group: agent
  href: https://artifacts.apis.io/stuart/well-known/stuart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stuart-well-known.yml
- group: other
  href: https://artifacts.apis.io/stuart/hosts/stuart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stuart-hosts.yml
- group: other
  href: https://artifacts.apis.io/stuart/vendors/stuart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stuart-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://stuart.com/resources/news/
- group: other
  title: ''
  type: Leadership
  url: https://stuart.com/life-at-stuart/team/
- group: company
  title: ''
  type: Blog
  url: https://blog.stuart.com/en
- group: start
  title: ''
  type: GettingStarted
  url: https://help.stuart.com/en/articles/7007518-getting-started-with-the-stuart-api
- group: auth
  href: https://artifacts.apis.io/stuart/security/stuart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stuart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stuart.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://stuart.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.stuart.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stuart.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stuart.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://stuart.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.stuart.com/
coverage:
  checked: '2026-11-26'
  detail: Developer portal pages are rendered via JavaScript, providing no machine‑readable spec.
  evidence:
  - status: 200
    url: https://stuart.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Stuart is a last‑mile delivery platform helping businesses deliver orders to customers quickly and efficiently. Acquired by Quiver, Stuart offers solutions for restaurants, grocery, retail, e‑commerce, and professional services, providing real‑time tracking, multiple transport options, and pricing from £5.50. Over 25,000 clients trust Stuart for fast, cost‑effective deliveries, with features like scheduled deliveries, courier partnerships, and a developer portal for API integration.
image: https://www.datocms-assets.com/8505/1619682277-thumbnails-06.png?auto=format&fit=max&w=1200
layout: provider
modified: '2026-11-25'
name: Stuart
nav: Providers
network: true
overview: 'Stuart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Logistics, and E-Commerce.


  The Stuart catalog on APIs.io includes 1 Spectral governance ruleset.


  Stuart''s developer surface includes authentication, engineering blog, getting-started guide, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Stuart Plans Pricing
  plan_count: 3
  slug: stuart-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Stuart API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: stuart-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 35.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.04
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 48.8
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 37.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stuart Authentication
  slug: stuart-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stuart Domain Security
  slug: stuart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stuart
tags:
- Company
- Delivery
- Logistics
- E-Commerce
website: https://stuart.com
---
