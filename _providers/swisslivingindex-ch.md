---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Swiss Living Index Agentic Access
  operation_count: 3
  slug: swisslivingindex-ch-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Open, official-source data for all 26 Swiss cantons (tax, rent, health premiums, sunshine, fiscal health, jobs, migration).
  name: Swiss Living Index API
  slug: swiss-living-index-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/swisslivingindex-ch/agentic-access/swisslivingindex-ch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swisslivingindex-ch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/swisslivingindex-ch/rules/swisslivingindex-ch-rules.yml
  title: ''
  type: Spectral
  url: rules/swisslivingindex-ch-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://swisslivingindex.ch/terms
- group: design
  href: https://artifacts.apis.io/swisslivingindex-ch/errors/swisslivingindex-ch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swisslivingindex-ch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/swisslivingindex-ch/conformance/swisslivingindex-ch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swisslivingindex-ch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/swisslivingindex-ch/llms/swisslivingindex-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swisslivingindex-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/swisslivingindex-ch/a2a/swisslivingindex-ch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/swisslivingindex-ch-a2a.yml
- group: build
  href: https://artifacts.apis.io/swisslivingindex-ch/mcp/swisslivingindex-ch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/swisslivingindex-ch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/swisslivingindex-ch/mcp/swisslivingindex-ch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/swisslivingindex-ch-mcp.yml
- group: auth
  href: https://artifacts.apis.io/swisslivingindex-ch/well-known/swisslivingindex-ch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swisslivingindex-ch-security.txt
- group: agent
  href: https://artifacts.apis.io/swisslivingindex-ch/well-known/swisslivingindex-ch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swisslivingindex-ch-well-known.yml
- group: other
  href: https://artifacts.apis.io/swisslivingindex-ch/hosts/swisslivingindex-ch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swisslivingindex-ch-hosts.yml
- group: other
  href: https://artifacts.apis.io/swisslivingindex-ch/vendors/swisslivingindex-ch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/swisslivingindex-ch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swisslivingindex.ch/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swisslivingindex.ch/privacy?lang=de
- group: auth
  href: https://artifacts.apis.io/swisslivingindex-ch/security/swisslivingindex-ch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swisslivingindex-ch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swisslivingindex-ch/security/swisslivingindex-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swisslivingindex-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swisslivingindex.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://swisslivingindex.ch/de/
- group: start
  title: ''
  type: GettingStarted
  url: https://swisslivingindex.ch/de/umzugsrechner/
- group: commercial
  title: ''
  type: Pricing
  url: https://swisslivingindex.ch/de/
created: '2026-11-25'
description: Swiss Living Index provides a comprehensive statistical overview of Switzerland, covering all 26 cantons and over 2,100 municipalities. It offers free, multilingual calculators and tools for taxes, rent, health insurance, cost of living, and more, all based on official data sources such as BFS, ESTV, and swisstopo. Users can compare regions, run relocation calculators, and access up-to-date price information without registration.
image: https://swisslivingindex.ch/og/swiss-living-index-de.png
layout: provider
mcp_servers:
- description: Remote MCP server at swisslivingindex.ch.
  name: Swiss Living Index MCP Server
  slug: swisslivingindex-ch-mcp-yml
modified: '2026-11-25'
name: Swiss Living Index
nav: Providers
network: true
overview: 'Swiss Living Index is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Statistics, Switzerland, Data, and Tools.


  The Swiss Living Index catalog on APIs.io includes 1 Spectral governance ruleset.


  Swiss Living Index''s developer surface includes documentation, getting-started guide, pricing, and 18 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Swiss Living Index API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: swisslivingindex-ch-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 21.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swiss Living Index Domain Security
  slug: swisslivingindex-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Swiss Living Index Vulnerability Disclosure
  slug: swisslivingindex-ch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: swisslivingindex-ch
tags:
- Company
- Statistics
- Switzerland
- Data
- Tools
website: https://swisslivingindex.ch/
---
