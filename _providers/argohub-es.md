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
    auth_clarity: false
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Public read-only MCP server (Streamable HTTP, no auth) that calculates ecommerce return rate and operational returns costs for one order cohort, separating return freight, handling, reconditioning and
  name: Argo Hub Coste de Devoluciones MCP
  slug: coste-devoluciones
- description: Public read-only MCP server that estimates which ARGO HUB fulfilment plan fits, calculates a monthly logistics budget and compares avoidable in-house warehouse costs with outsourcing.
  name: Argo Hub Fulfillment Ecommerce MCP
  slug: fulfillment-ecommerce
- description: Public read-only MCP server that calculates parcel volumetric weight from dimensions, the caller's carrier divisor and optional rounding rule, and compares it with actual weight.
  name: Argo Hub Volumetric Weight MCP
  slug: peso-volumetrico
- description: Public read-only MCP server that calculates parcel preparation hours and average capacity needs from parcels, minutes per parcel, other work and productive hours.
  name: Argo Hub Picking and Packing MCP
  slug: picking-packing
- description: Public read-only MCP server that calculates a SKU reorder point, stock coverage and indicative replenishment quantity from daily demand, lead time, safety stock and committed units.
  name: Argo Hub Stock Reorder MCP
  slug: reposicion-stock
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/argohub-es/integrations/argohub-es-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/argohub-es-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/argohub-es/plans/argohub-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/argohub-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/argohub-es/conventions/argohub-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/argohub-es-conventions.yml
- group: agent
  href: https://artifacts.apis.io/argohub-es/llms/argohub-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argohub-es-llms.txt
- group: other
  href: https://artifacts.apis.io/argohub-es/hosts/argohub-es-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/argohub-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/argohub-es/vendors/argohub-es-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/argohub-es-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.argohub.es/
- group: auth
  href: https://artifacts.apis.io/argohub-es/security/argohub-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argohub-es-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.argohub.es/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.argohub.es/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.argohub.es/legal/aviso-legal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.argohub.es/en/privacy
created: '2026-12-24'
description: ARGO HUB is an ecommerce fulfilment and 3PL operator with its physical warehouse in Gójar, Granada, Spain, offering storage, picking and packing, returns management and fulfilment for Shopify, WooCommerce and PrestaShop stores across Spain. It publishes free ecommerce calculators as public, read-only, unauthenticated MCP servers listed in the official MCP registry, including Argo Hub Coste de Devoluciones (returns rate and returns cost calculator), plus fulfilment budget, volumetric weight, stock reorder point and picking workload calculators.
image: https://www.argohub.es/og?path=%2F
layout: provider
mcp_servers:
- description: Remote MCP server at www.argohub.es; 7 tools listed.
  name: ARGO HUB calculator MCP servers
  slug: argo-hub-coste-devoluciones
modified: '2026-12-24'
name: ARGO HUB
nav: Providers
network: true
overview: 'ARGO HUB is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Fulfillment, Logistics, and Warehousing.


  ARGO HUB''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: ARGO HUB Plans Pricing
  plan_count: 5
  slug: argohub-es-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: ARGO HUB Rate Limits
  slug: argohub-es-rate-limits
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.97
  coverage:
    artifact_dirs: 11
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 80.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ARGO HUB Domain Security
  slug: argohub-es-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: argohub-es
tags:
- Company
- E-Commerce
- Fulfillment
- Logistics
- Warehousing
- Returns
- MCP
- Calculators
- Spain
website: https://www.argohub.es/
---
