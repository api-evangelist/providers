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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LoadingMCP Agentic Access
  operation_count: 1
  slug: loadingmcp-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: 3D container & truck load planning with compliance engine via REST API.
  name: LoadingMCP API
  slug: loadingmcp-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/loadingmcp-com/agentic-access/loadingmcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loadingmcp-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loadingmcp-com/rules/loadingmcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/loadingmcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/loadingmcp-com/errors/loadingmcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loadingmcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loadingmcp-com/conformance/loadingmcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loadingmcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loadingmcp-com/llms/loadingmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loadingmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/loadingmcp-com/hosts/loadingmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loadingmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loadingmcp-com/vendors/loadingmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loadingmcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loadingmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loadingmcp.com/privacy
- group: auth
  href: https://artifacts.apis.io/loadingmcp-com/security/loadingmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loadingmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loadingmcp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://loadingmcp.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://navo24.com/developers/reference/loading
created: '2026-11-17'
description: LoadingMCP provides a 3D container and truck load planning platform with compliance checks for VGM, IMDG, axle loads, and crush. Users can right‑size containers, pack them in 3D, and run full load‑safety and compliance verification. The service offers a free demo without login and includes an API and MCP for integration.
image: https://loadingmcp.com/og-image.png
layout: provider
modified: '2026-11-17'
name: LoadingMCP
nav: Providers
network: true
overview: 'LoadingMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, 3DPlanning, Container Loading, Compliance, and Transportation.


  The LoadingMCP catalog on APIs.io includes 1 Spectral governance ruleset.


  LoadingMCP''s developer surface includes pricing, documentation, and 11 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: LoadingMCP API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: loadingmcp-com-rules
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loadingmcp-com/loadingmcp-com-2026-12-08T225052.png
security:
- kind: domain-security
  name: LoadingMCP Domain Security
  slug: loadingmcp-com-domain-security
  summary_line: TLSv1.3
slug: loadingmcp-com
tags:
- Logistics
- 3DPlanning
- Container Loading
- Compliance
- Transportation
website: https://loadingmcp.com/
---
