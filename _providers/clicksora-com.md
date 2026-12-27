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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.clicksora.com
  baseurl_source: declared
  description: Clicksora API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Clicksora API
  slug: clicksora-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/clicksora-com/plans/clicksora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clicksora-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clicksora-com/rules/clicksora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clicksora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clicksora-com/json-ld/clicksora-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clicksora-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clicksora-com/vocabulary/clicksora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clicksora-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clicksora-com/data-model/clicksora-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clicksora-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clicksora-com/changelog/clicksora-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clicksora-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.clicksora.com/security
- group: design
  href: https://artifacts.apis.io/clicksora-com/lifecycle/clicksora-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clicksora-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clicksora-com/conformance/clicksora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clicksora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clicksora-com/llms/clicksora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clicksora-com-llms.txt
- group: other
  href: https://artifacts.apis.io/clicksora-com/hosts/clicksora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clicksora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clicksora-com/vendors/clicksora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clicksora-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clicksora.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.clicksora.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clicksora.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clicksora.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.clicksora.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.clicksora.com/changelog
- group: auth
  href: https://artifacts.apis.io/clicksora-com/security/clicksora-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clicksora-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clicksora-com/security/clicksora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clicksora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clicksora.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.clicksora.com/docs/api
coverage:
  checked: '2026-12-07'
  detail: The API documentation is provided as HTML pages without a downloadable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://www.clicksora.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: Clicksora provides click fraud protection software for advertisers on Google, Meta, TikTok, LinkedIn, and Microsoft Ads. It scores every paid click as the page loads, blocks fraudulent traffic, and automatically adds IP exclusions to ad accounts. Features include session replay, heatmaps, traffic analytics, and real‑time fraud detection, helping businesses prevent wasted ad spend and improve campaign ROI.
image: https://www.clicksora.com/api/og?title=Stop%20Fake%20Traffic%20from%20Draining%20Your%20Ad%20Budget&eyebrow=Click%20Fraud%20Protection
json_schemas:
- name: GetApiV1DomainsResponse
  property_count: 3
  slug: clicksora-com-get-api-v1-domains-response
- name: GetDomainsResponse
  property_count: 3
  slug: clicksora-com-get-domains-response
jsonld:
- class_count: 2
  name: Clicksora Com Context
  property_count: 3
  slug: clicksora-com-context
layout: provider
modified: '2026-12-07'
name: Clicksora
nav: Providers
network: true
overview: 'Clicksora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Fraud Prevention, Click Analytics, and Software-as-a-Service.


  The Clicksora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clicksora''s developer surface includes changelog, pricing, documentation, and 19 more developer resources.'
plans:
- name: Clicksora Plans Pricing
  plan_count: 3
  slug: clicksora-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Clicksora API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: clicksora-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 35.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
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
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clicksora Domain Security
  slug: clicksora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clicksora Trust Center
  slug: clicksora-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: clicksora-com
tags:
- Company
- Advertising
- Fraud Prevention
- Click Analytics
- Software-as-a-Service
website: https://www.clicksora.com
---
