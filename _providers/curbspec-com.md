---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    openapi_examples: documented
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
  score: 7.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (registry name io.github.swantron/curbspec) exposing one tool, check_vehicle, which takes a VIN, pasted listing text or a free-text description plus mileage and returns the same free
  name: CurbSpec MCP Server
  slug: curbspec-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/curbspec-com/plans/curbspec-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curbspec-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/curbspec-com/llms/curbspec-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curbspec-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/curbspec-com/mcp/curbspec-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/curbspec-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/curbspec-com/hosts/curbspec-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curbspec-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/curbspec-com/vendors/curbspec-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curbspec-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/curbspec-com/packages/curbspec-com-packages.yml
  title: ''
  type: SDKs
  url: packages/curbspec-com-packages.yml
- group: build
  href: https://artifacts.apis.io/curbspec-com/packages/curbspec-com-packages.yml
  title: ''
  type: Packages
  url: packages/curbspec-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/curbspec-com/security/curbspec-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curbspec-com-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curbspec.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curbspec.com/terms
- group: build
  title: ''
  type: BrowserExtension
  url: https://curbspec.com/vin-checker-extension
- group: company
  title: ''
  type: Website
  url: https://curbspec.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://curbspec.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/curbspec-com/terms/curbspec-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curbspec-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curbspec-com/privacy/curbspec-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curbspec-com-privacy-policy.yml
created: '2026-11-04'
description: 'CurbSpec (curbspec.com) is a used-vehicle research tool that compiles a one-time, frozen report from a VIN, a listing, or year/model/mileage: upcoming maintenance spend at the stated mileage, known mechanical issues, and NHTSA safety recalls and campaigns filtered to that vehicle. The preview is free and the full sheet unlocks for a one-time $12.99 (no subscription, no account, no ads). It is not a title or accident history report, and is unrelated to construction curb specifications. CurbSpec also publishes a remote MCP server (POST /api/mcp, tool check_vehicle, registry name io.github.swantron/curbspec) and a Chrome VIN checker extension. Publisher: a sole proprietorship of Joe Swanson, Bozeman, Montana.'
examples:
- key_count: 3
  name: CurbSpec Mcp Tools List
  slug: curbspec-com-mcp-tools-list
image: https://curbspec.com/opengraph-image?869d04d74a0f058c
json_schemas:
- name: check_vehicle input
  property_count: 3
  slug: curbspec-com-check-vehicle-input
layout: provider
mcp_servers:
- description: 'Remote MCP server published by CurbSpec (MCP registry name io.github.swantron/curbspec), documented in https://curbspec.com/llms.txt as "MCP: POST /api/mcp tool check_vehicle". Probed 2026-11-04 with '
  name: CurbSpec MCP Server
  slug: curbspec-mcp-server
modified: '2026-11-04'
name: CurbSpec
nav: Providers
network: true
overview: CurbSpec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Used Vehicles, VIN, and Vehicle History.
plans:
- name: CurbSpec Plans Pricing
  plan_count: 2
  slug: curbspec-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: CurbSpec Rate Limits
  slug: curbspec-com-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 50.4
    catalog_earned_first_party: 8.0
    catalog_gap: 64.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 16.3
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CurbSpec Authentication
  slug: curbspec-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CurbSpec Domain Security
  slug: curbspec-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: curbspec-com
tags:
- Company
- Automotive
- Used Vehicles
- VIN
- Vehicle History
- Vehicle Recalls
- Maintenance
- MCP
website: https://curbspec.com/
---
