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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/spark-thermionics/llms/spark-thermionics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spark-thermionics-llms.txt
- group: agent
  href: https://artifacts.apis.io/spark-thermionics/mcp/spark-thermionics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spark-thermionics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spark-thermionics/well-known/spark-thermionics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spark-thermionics-well-known.yml
- group: other
  href: https://artifacts.apis.io/spark-thermionics/hosts/spark-thermionics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spark-thermionics-hosts.yml
- group: other
  href: https://artifacts.apis.io/spark-thermionics/vendors/spark-thermionics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spark-thermionics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spark-thermionics/security/spark-thermionics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-thermionics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sparkthermionics.com/
coverage:
  checked: '2026-12-23'
  detail: Spark Thermionics builds thermionic energy-conversion hardware and runs no API of its own; the only machine-readable surfaces on www.sparkthermionics.com are the Wix-generated llms.txt, well-known documents and the Wix Site Visitor Assistant MCP at /_api/mcp, all vendor tenancies of its Wix-hosted two-page site.
  evidence:
  - status: 200
    url: https://www.sparkthermionics.com/
  - status: 200
    url: https://www.sparkthermionics.com/llms.txt
  - status: 200
    url: https://www.sparkthermionics.com/_api/mcp
  - status: 200
    url: https://www.sparkthermionics.com/careers
  reason: tenant-only
  state: none
created: '2026-12-23'
description: Spark Thermionics, Inc. is a Berkeley, California energy hardware startup developing "a power plant on a chip" fueled by thermionic energy conversion. Its Wix-hosted site (home and careers pages) carries a contact form and info@sparkthermionics.com and lists hardware roles; the company publishes no developer program or API of its own. Backed by First Round Capital.
layout: provider
mcp_servers:
- description: Remote MCP server at www.sparkthermionics.com; 10 tools listed.
  name: Spark Thermionics site MCP (Wix-operated)
  slug: site-visitor-assistant-for-site-spark-thermionics-https-www-sparkthermionics-com-api-mcp
modified: '2026-12-23'
name: Spark Thermionics
nav: Providers
network: true
overview: Spark Thermionics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Hardware, Thermionics, and Power Generation.
plans:
- name: Spark Thermionics Plans Pricing
  plan_count: 0
  slug: spark-thermionics-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Spark Thermionics Rate Limits
  slug: spark-thermionics-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 6.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spark Thermionics Domain Security
  slug: spark-thermionics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spark-thermionics
tags:
- Company
- Energy
- Hardware
- Thermionics
- Power Generation
- Startups
website: https://www.sparkthermionics.com/
---
