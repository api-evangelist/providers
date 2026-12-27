---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Energizer Holdings API provides access to platform services and data for enterprise integration and automation.
  name: Energizer Holdings API
  slug: energizer-holdings-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/energizer-holdings/llms/energizer-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energizer-holdings-llms.txt
- group: other
  href: https://artifacts.apis.io/energizer-holdings/hosts/energizer-holdings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energizer-holdings-hosts.yml
- group: build
  href: https://artifacts.apis.io/energizer-holdings/integrations/energizer-holdings-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/energizer-holdings-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://energizer.com/media/
- group: commercial
  href: https://artifacts.apis.io/energizer-holdings/plans/energizer-holdings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/energizer-holdings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/energizer-holdings/rate-limits/energizer-holdings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energizer-holdings-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/energizer-holdings/finops/energizer-holdings-finops.yml
  title: ''
  type: FinOps
  url: finops/energizer-holdings-finops.yml
- group: auth
  href: https://artifacts.apis.io/energizer-holdings/security/energizer-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energizer-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/energizer
- group: company
  title: ''
  type: Website
  url: https://www.energizer.com
coverage:
  checked: '2026-12-06'
  detail: Unable to retrieve any OpenAPI/AsyncAPI/GraphQL/WSDL spec from the provider's API host; no machine‑readable contract is published.
  evidence:
  - status: DNS resolution failed
    url: https://api.energizer.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-04-19'
description: Energizer Holdings, Inc. is a leading global manufacturer of batteries and portable power solutions, serving consumers, businesses, and industrial markets. The company offers a wide range of alkaline, lithium, rechargeable, and specialty batteries, as well as lighting and power accessories. Its API provides programmatic access to product information, inventory data, pricing, and partner integration capabilities, enabling developers to build applications that query battery specifications, check stock levels, retrieve pricing, and integrate ordering workflows. The API supports enterprise customers, OEM partners, and developers seeking to incorporate Energizer’s product data into e‑commerce platforms, asset‑management tools, and IoT solutions.
finops:
- has_sources: true
  method: generated
  name: Energizer Holdings Finops
  primary_unit: ''
  service_category: Consumer Products Integration
  slug: energizer-holdings-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/energizer-holdings.png
layout: provider
modified: '2026-04-19'
name: Energizer Holdings
nav: Providers
network: true
overview: Energizer Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Products, Batteries, Chargers, Lighting, and OEM.
plans:
- name: Energizer Holdings Plans Pricing
  plan_count: 1
  slug: energizer-holdings-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Energizer Holdings Rate Limits
  slug: energizer-holdings-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/energizer-holdings/energizer-holdings-2026-06-20T180707.png
security:
- kind: domain-security
  name: Energizer Holdings Domain Security
  slug: energizer-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energizer-holdings
tags:
- Consumer Products
- Batteries
- Chargers
- Lighting
- OEM
- Industrial
- Sustainability - Consumer Products - Batteries
website: https://www.energizer.com
---
