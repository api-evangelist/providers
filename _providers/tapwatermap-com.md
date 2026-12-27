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
api_count: 1
apis:
- description: TapWaterMap runs a free, public Model Context Protocol (MCP) server allowing AI assistants to query US tap‑water quality data without signup or API key.
  name: TapWaterMap MCP
  slug: tapwatermap-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tapwatermap-com/llms/tapwatermap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapwatermap-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tapwatermap-com/hosts/tapwatermap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapwatermap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapwatermap-com/vendors/tapwatermap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapwatermap-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tapwatermap-com/security/tapwatermap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapwatermap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapwatermap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tapwatermap.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://tapwatermap.com/developers/
- group: operate
  title: ''
  type: Support
  url: https://tapwatermap.com/about/
- group: company
  title: ''
  type: Blog
  url: https://tapwatermap.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tapwatermap.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tapwatermap.com/privacy/
coverage:
  checked: '2026-11-26'
  detail: The provider offers a free MCP endpoint but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://tapwatermap.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TapWaterMap provides plain‑English translations of EPA drinking‑water data for cities across the United States. The site lets users search by city or state to view water quality information, methodology, and source references, aiming to make public water data accessible without technical jargon or sales pitches. It aggregates EPA SDWIS records for all 50 states, presenting them in a clear, searchable interface.
image: https://tapwatermap.com/og.png
layout: provider
modified: '2026-11-26'
name: TapWaterMap
nav: Providers
network: true
overview: 'TapWaterMap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Data, EPA, and Public Health.


  TapWaterMap''s developer surface includes documentation, API reference, support, engineering blog, and 7 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TapWaterMap Domain Security
  slug: tapwatermap-com-domain-security
  summary_line: TLSv1.3
slug: tapwatermap-com
tags:
- Water
- Data
- EPA
- Public Health
website: https://tapwatermap.com/
---
