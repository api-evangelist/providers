---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for accessing PrepPort services such as order creation, shipment tracking, and product sourcing.
  name: PrepPort API
  slug: prepport-api
- description: 'PrepPort Global API as documented publicly: 96 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PrepPort Global API
  slug: prepportglobal-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/prepportglobal-com/rules/prepportglobal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prepportglobal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prepportglobal-com/vocabulary/prepportglobal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prepportglobal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prepportglobal-com/conformance/prepportglobal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prepportglobal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prepportglobal-com/llms/prepportglobal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prepportglobal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prepportglobal-com/hosts/prepportglobal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prepportglobal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prepportglobal-com/vendors/prepportglobal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prepportglobal-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://prepportglobal.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prepportglobal.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://prepportglobal.com/get-started
- group: auth
  href: https://artifacts.apis.io/prepportglobal-com/security/prepportglobal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prepportglobal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prepportglobal.com/
coverage:
  checked: '2026-11-21'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://prepportglobal.com/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PrepPort Global provides end‑to‑end China fulfillment, sourcing, inspection and logistics services for e‑commerce sellers. It helps merchants source products from Chinese suppliers, conduct quality inspections, store inventory, pack and ship orders to marketplaces such as Amazon and Shopify. The platform offers a customer portal, API access, and webhooks to automate order creation, shipment tracking, and payment evidence, enabling businesses to scale their cross‑border operations efficiently.
image: https://prepportglobal.com/cn-fulfillops-warehouse-hero.png
layout: provider
modified: '2026-11-21'
name: PrepPort Global
nav: Providers
network: true
overview: 'PrepPort Global is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Fulfillment, Sourcing, China, and E-Commerce.


  The PrepPort Global catalog on APIs.io includes 1 Spectral governance ruleset.


  PrepPort Global''s developer surface includes support, getting-started guide, and 9 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: PrepPort Global API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: prepportglobal-com-rules
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 16.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.55
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 9.5
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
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
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PrepPort Global Domain Security
  slug: prepportglobal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prepportglobal-com
tags:
- Logistics
- Fulfillment
- Sourcing
- China
- E-Commerce
website: https://prepportglobal.com/
---
