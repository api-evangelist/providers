---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://open-api.getklar.com
  baseurl_source: declared
  description: 'Klar API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Klar API
  slug: getklar-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/getklar-com/plans/getklar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getklar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getklar-com/rules/getklar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getklar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getklar-com/json-ld/getklar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getklar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getklar-com/vocabulary/getklar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getklar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getklar-com/data-model/getklar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getklar-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getklar.com/
- group: auth
  href: https://artifacts.apis.io/getklar-com/authentication/getklar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getklar-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getklar-com/conformance/getklar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getklar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getklar-com/llms/getklar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getklar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getklar-com/well-known/getklar-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getklar-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/getklar-com/well-known/getklar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getklar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getklar-com/hosts/getklar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getklar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getklar-com/vendors/getklar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getklar-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://getklar.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getklar.com/
- group: auth
  href: https://artifacts.apis.io/getklar-com/security/getklar-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getklar-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getklar-com/security/getklar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getklar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getklar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://app.getklar.com/app/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://getklar.com/set-up
- group: company
  title: ''
  type: Blog
  url: https://getklar.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getklar.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getklar.com/data-protection
- group: operate
  title: ''
  type: Support
  url: https://help.getklar.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://help.getklar.com/en/articles/16145797-klar-public-api.md
  - status: 200
    url: https://api.getklar.com/public/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Klar provides eCommerce marketing analytics and attribution platform, offering multi‑touch attribution, incremental measurement, creative analysis, retention analysis, influencer reporting and real‑time profitability insights. The solution helps online brands understand growth drivers, optimize marketing spend, and improve customer lifetime value through unified data and machine‑learning models.
image: https://cdn.prod.website-files.com/68eb0ed8d626e182014db390/691b2dd5ae8a54debf61a974_Open%20Graph.jpg
json_schemas:
- name: GetCogsStatusResponse
  property_count: 4
  slug: getklar-com-get-cogs-status-response
- name: GetLogisticsCostsStateResponse
  property_count: 4
  slug: getklar-com-get-logistics-costs-state-response
- name: GetOrdersStatusResponse
  property_count: 4
  slug: getklar-com-get-orders-status-response
- name: GetPublicAttributionResponse
  property_count: 26
  slug: getklar-com-get-public-attribution-response
- name: GetRefundsStatusResponse
  property_count: 4
  slug: getklar-com-get-refunds-status-response
- name: GetTransactionCostsStatusResponse
  property_count: 4
  slug: getklar-com-get-transaction-costs-status-response
jsonld:
- class_count: 7
  name: Getklar Com Context
  property_count: 32
  slug: getklar-com-context
layout: provider
modified: '2026-11-09'
name: Klar
nav: Providers
network: true
overview: 'Klar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketing, Analytics, Attribution, and Software-as-a-Service.


  The Klar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Klar''s developer surface includes authentication, pricing, documentation, API reference, getting-started guide, engineering blog, support, and 17 more developer resources.'
plans:
- name: Klar Plans Pricing
  plan_count: 2
  slug: getklar-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Klar API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: getklar-com-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 38.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.5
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
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getklar-com/getklar-com-2026-12-08T212111.png
security:
- kind: authentication
  name: Klar Authentication
  slug: getklar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Klar Domain Security
  slug: getklar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Klar Trust Center
  slug: getklar-com-trust-center
  summary_line: ISO 27001, GDPR
slug: getklar-com
tags:
- E-Commerce
- Marketing
- Analytics
- Attribution
- Software-as-a-Service
website: https://getklar.com/
---
