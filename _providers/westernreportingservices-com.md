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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.westernreportingservices.com
  baseurl_source: declared
  description: Western Reporting Services API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Western Reporting Services API
  slug: westernreportingservices-com-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/westernreportingservices-com/rules/westernreportingservices-com-rules.yml
  title: ''
  type: Spectral
  url: rules/westernreportingservices-com-rules.yml
- group: design
  href: https://artifacts.apis.io/westernreportingservices-com/vocabulary/westernreportingservices-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/westernreportingservices-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/westernreportingservices-com/conformance/westernreportingservices-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/westernreportingservices-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/westernreportingservices-com/llms/westernreportingservices-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westernreportingservices-com-llms.txt
- group: build
  href: https://artifacts.apis.io/westernreportingservices-com/mcp/westernreportingservices-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/westernreportingservices-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/westernreportingservices-com/mcp/westernreportingservices-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/westernreportingservices-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/westernreportingservices-com/hosts/westernreportingservices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westernreportingservices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/westernreportingservices-com/vendors/westernreportingservices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westernreportingservices-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/westernreportingservices-com/security/westernreportingservices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westernreportingservices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.westernreportingservices.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.westernreportingservices.com/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.westernreportingservices.com/api/v1/
- group: docs
  title: ''
  type: Documentation
  url: https://www.westernreportingservices.com/llms.txt
coverage:
  checked: '2026-11-28'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.westernreportingservices.com/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Western Reporting Services is an independent court reporting firm based in Las Vegas, Nevada. Founded in 1990, they provide deposition reporting, realtime reporting, transcript services, legal videography, interpreter services, and nationwide referrals. Their locally owned team serves litigators with accurate transcripts and personalized support, emphasizing confidentiality and professionalism.
image: https://www.westernreportingservices.com/opengraph-image?3603bb02b61bf7e4
layout: provider
mcp_servers:
- description: Remote MCP server at www.westernreportingservices.com.
  name: Western Reporting Services MCP Server
  slug: westernreportingservices-com-mcp-yml
modified: '2026-11-28'
name: Western Reporting Services
nav: Providers
network: true
overview: 'Western Reporting Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Court Reporting, Litigation Support, Real-Time Reporting, Legal Videography, and Nationwide Reporter Referral.


  The Western Reporting Services catalog on APIs.io includes 1 Spectral governance ruleset.


  Western Reporting Services'' developer surface includes API reference, documentation, and 11 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Western Reporting Services API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: westernreportingservices-com-rules
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 18.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Western Reporting Services Domain Security
  slug: westernreportingservices-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: westernreportingservices-com
tags:
- Court Reporting
- Litigation Support
- Real-Time Reporting
- Legal Videography
- Nationwide Reporter Referral
- Conference Rooms
- Remote Depositions
website: https://www.westernreportingservices.com/
---
