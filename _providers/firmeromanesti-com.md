---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
- description: Public Model Context Protocol (MCP) API for AI agents providing company data and search capabilities. No authentication required.
  name: Conector MCP
  slug: conector-mcp
artifact_total: 2
common:
- group: start
  href: https://artifacts.apis.io/firmeromanesti-com/sandbox/firmeromanesti-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/firmeromanesti-com-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/firmeromanesti-com/llms/firmeromanesti-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firmeromanesti-com-llms.txt
- group: other
  href: https://artifacts.apis.io/firmeromanesti-com/hosts/firmeromanesti-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firmeromanesti-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/firmeromanesti-com/vendors/firmeromanesti-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firmeromanesti-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firmeromanesti.com/mcp/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://firmeromanesti.com/mcp/docs
- group: auth
  href: https://artifacts.apis.io/firmeromanesti-com/security/firmeromanesti-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firmeromanesti-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firmeromanesti.com/
created: '2026-11-08'
description: Firme Românești provides a sales intelligence platform for B2B prospecting in Romania, aggregating public company data from official registries and offering AI‑driven search, filtering by industry, location, revenue, and other signals. The service includes pricing plans, a comprehensive directory of over 3.9 million Romanian companies, and tools for building targeted outreach lists.
image: https://firmeromanesti.com/opengraph-image
layout: provider
modified: '2026-11-08'
name: Firme Românești
nav: Providers
network: true
overview: 'Firme Românești is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B, Sales Intelligence, Romania, and Artificial Intelligence.


  Firme Românești''s developer surface includes sandbox, documentation, and 6 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 10.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Firme Românești Domain Security
  slug: firmeromanesti-com-domain-security
  summary_line: TLSv1.3
slug: firmeromanesti-com
tags:
- Company
- B2B
- Sales Intelligence
- Romania
- Artificial Intelligence
website: https://firmeromanesti.com/
---
