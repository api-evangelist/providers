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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/alpha-natural-resources/hosts/alpha-natural-resources-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alpha-natural-resources-hosts.yml
- group: auth
  href: https://artifacts.apis.io/alpha-natural-resources/security/alpha-natural-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpha-natural-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alphanr.com/
- group: operate
  title: ''
  type: Support
  url: https://www.alphanr.com/contact/
- group: agent
  href: https://artifacts.apis.io/alpha-natural-resources/well-known/alpha-natural-resources-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alpha-natural-resources-well-known.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.alphanr.com/
  reason: no-developer-program
  state: none
created: '2024-01-01'
description: Alpha Natural Resources is a producer of metallurgical and thermal coal in the United States, mining and processing coal for steelmaking and electric power generation. The company does not offer public developer APIs, but participates in commodity trading data exchanges and supply chain integration with steel producers and utilities.
features:
- description: EDI and supply chain integration with steel producers and electric utilities for coal supply contract management and shipment tracking.
  name: Supply Chain Integration
- description: Participation in commodity trading data networks for metallurgical and thermal coal price discovery and contract settlement.
  name: Commodity Data Exchange
- description: Internal operational data systems for mine production, safety metrics, environmental compliance, and logistics management.
  name: Mining Operations Data
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alpha-natural-resources.png
integrations:
- description: Electronic data interchange with steel producers and utilities for purchase orders, advance ship notices, and invoices.
  name: EDI Networks
- description: Data integration with commodity trading systems for coal price indices and contract settlement.
  name: Commodity Trading Platforms
layout: provider
modified: '2026-06-20'
name: Alpha Natural Resources
nav: Providers
network: true
overview: 'Alpha Natural Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Coal, Natural Resources, Energy, and Commodities.


  Alpha Natural Resources'' developer surface includes support and 4 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpha-natural-resources/alpha-natural-resources-2026-07-25T195753.png
security:
- kind: domain-security
  name: Alpha Natural Resources Domain Security
  slug: alpha-natural-resources-domain-security
  summary_line: no transport/DNS hardening detected
slug: alpha-natural-resources
tags:
- Mining
- Coal
- Natural Resources
- Energy
- Commodities
use_cases:
- description: Supply chain integration with integrated steel mills for metallurgical coal delivery scheduling, quality certificates, and logistics coordination.
  name: Steel Producer Integration
- description: Long-term thermal coal supply contract management with electric utilities including delivery scheduling and quality reporting.
  name: Utility Coal Supply
website: https://www.alphanr.com/
---
