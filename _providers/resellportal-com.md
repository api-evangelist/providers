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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ResellPortal API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: ResellPortal API
  slug: resellportal-com-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/resellportal-com/plans/resellportal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resellportal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/resellportal-com/rules/resellportal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/resellportal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/resellportal-com/json-ld/resellportal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resellportal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/resellportal-com/vocabulary/resellportal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resellportal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/resellportal-com/data-model/resellportal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resellportal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/resellportal-com/conformance/resellportal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resellportal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resellportal-com/llms/resellportal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resellportal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resellportal-com/well-known/resellportal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resellportal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resellportal-com/hosts/resellportal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resellportal-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resellportal.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resellportal.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://panel.resellportal.com/docs/hardware-usage/tap-orders-styles-fulfillment
- group: auth
  href: https://artifacts.apis.io/resellportal-com/security/resellportal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resellportal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resellportal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://panel.resellportal.com/docs
- group: company
  title: ''
  type: Blog
  url: https://resellportal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://resellportal.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://resellportal.com/api
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://panel.resellportal.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ResellPortal provides a white‑label platform that lets agencies and resellers launch their own digital services business. It offers a catalog of over 30 AI‑driven and SaaS products—including CRM, invoicing, e‑signature, VPN, eSIM, and AI assistants—that can be branded and sold under the reseller’s own name. Users can set prices, manage orders, and keep 100% of retail revenue, with no monthly platform fees.
image: https://resellportal.com/assets/img/og/home.jpg?v=1794142606
json_schemas:
- name: PostWpJsonResellportalV1OrdersRequest
  property_count: 1
  slug: resellportal-com-post-wp-json-resellportal-v1-orders-request
jsonld:
- class_count: 1
  name: Resellportal Com Context
  property_count: 1
  slug: resellportal-com-context
layout: provider
modified: '2026-11-23'
name: ResellPortal
nav: Providers
network: true
overview: 'ResellPortal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include White Label, Software-as-a-Service, Reseller, Artificial Intelligence, and Digital Services.


  The ResellPortal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ResellPortal''s developer surface includes getting-started guide, documentation, engineering blog, pricing, API reference, and 13 more developer resources.'
plans:
- name: ResellPortal Plans Pricing
  plan_count: 32
  slug: resellportal-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: ResellPortal API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: resellportal-com-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResellPortal Domain Security
  slug: resellportal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resellportal-com
tags:
- White Label
- Software-as-a-Service
- Reseller
- Artificial Intelligence
- Digital Services
website: https://resellportal.com/
---
