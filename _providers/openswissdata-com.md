---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Open Swiss Data Agentic Access
  operation_count: 10
  slug: openswissdata-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Cantons API from Open Swiss Data — 2 operation(s) for cantons.
  name: Open Swiss Data Cantons API
  slug: openswissdata-com-cantons-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Communes API from Open Swiss Data — 1 operation(s) for communes.
  name: Open Swiss Data Communes API
  slug: openswissdata-com-communes-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Company API from Open Swiss Data — 1 operation(s) for company.
  name: Open Swiss Data Company API
  slug: openswissdata-com-company-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Datasets API from Open Swiss Data — 2 operation(s) for datasets.
  name: Open Swiss Data Datasets API
  slug: openswissdata-com-datasets-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Localities API from Open Swiss Data — 1 operation(s) for localities.
  name: Open Swiss Data Localities API
  slug: openswissdata-com-localities-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Sources API from Open Swiss Data — 1 operation(s) for sources.
  name: Open Swiss Data Sources API
  slug: openswissdata-com-sources-api
- baseURL: https://www.openswissdata.com
  baseurl_source: declared
  description: The Tariff API from Open Swiss Data — 2 operation(s) for tariff.
  name: Open Swiss Data Tariff API
  slug: openswissdata-com-tariff-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/openswissdata-com/capabilities/openswissdata-com-capability-edges.yml
  title: Open Swiss Data Business Capability Map
  type: CapabilityMap
  url: capabilities/openswissdata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openswissdata-com/agentic-access/openswissdata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openswissdata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openswissdata-com/plans/openswissdata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openswissdata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openswissdata-com/rules/openswissdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openswissdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openswissdata-com/errors/openswissdata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openswissdata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openswissdata-com/conformance/openswissdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openswissdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openswissdata-com/llms/openswissdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openswissdata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/openswissdata-com/mcp/openswissdata-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openswissdata-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/openswissdata-com/hosts/openswissdata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openswissdata-com-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.openswissdata.com/blog
- group: auth
  href: https://artifacts.apis.io/openswissdata-com/security/openswissdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openswissdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openswissdata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openswissdata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.openswissdata.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openswissdata.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.openswissdata.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openswissdata.com/legal/cgv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openswissdata.com/legal/privacy
created: '2026-11-19'
description: Open Swiss Data provides independent access to Swiss federal data sets, including FINMA registry, customs tariffs, and various classifications such as NOGA, NACE, and ISIC. The service offers structured files in CSV, JSON, Parquet, and SQL formats, with provenance documentation and cryptographic signatures to ensure data integrity. Users can purchase data packages or access free samples via the MCP platform, and the platform includes support, pricing information, and legal terms.
image: https://www.openswissdata.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.openswissdata.com.
  name: Open Swiss Data MCP Server
  slug: openswissdata-com-mcp-yml
modified: '2026-11-19'
name: Open Swiss Data
nav: Providers
network: true
overview: 'Open Swiss Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cantons API, Communes API, Company API, and 4 more. Tagged areas include Company, Data, Finance, Switzerland, and Open Data.


  The Open Swiss Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Swiss Data''s developer surface includes engineering blog, documentation, API reference, pricing, support, and 13 more developer resources.'
plans:
- name: Open Swiss Data Plans Pricing
  plan_count: 8
  slug: openswissdata-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Open Swiss Data API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 2
  slug: openswissdata-com-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.3
      score: 16.5
      weight: 0.15
    base: 37.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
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
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Open Swiss Data Domain Security
  slug: openswissdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: openswissdata-com
tags:
- Company
- Data
- Finance
- Switzerland
- Open Data
website: https://openswissdata.com/
---
