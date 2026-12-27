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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mind the Gates Agentic Access
  operation_count: 6
  slug: mindthegates-uk-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://mindthegates.uk
  baseurl_source: declared
  description: The crossings API from Mind the Gates — 6 operation(s) for crossings.
  name: Mind the Gates Crossings API
  slug: mindthegates-uk-crossings-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/mindthegates-uk/agentic-access/mindthegates-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mindthegates-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/rules/mindthegates-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/mindthegates-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/json-ld/mindthegates-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mindthegates-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/vocabulary/mindthegates-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mindthegates-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/data-model/mindthegates-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mindthegates-uk-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mindthegates-uk/security/mindthegates-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mindthegates-uk-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/errors/mindthegates-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mindthegates-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mindthegates-uk/conformance/mindthegates-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mindthegates-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mindthegates-uk/mcp/mindthegates-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mindthegates-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mindthegates-uk/well-known/mindthegates-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mindthegates-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/mindthegates-uk/well-known/mindthegates-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindthegates-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindthegates-uk/hosts/mindthegates-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mindthegates-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/mindthegates-uk/vendors/mindthegates-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mindthegates-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mindthegates-uk/security/mindthegates-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mindthegates-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mindthegates-uk/security/mindthegates-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindthegates-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mindthegates.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://mindthegates.uk/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mindthegates.uk/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mindthegates.uk/privacy
- group: operate
  title: ''
  type: Contact
  url: https://mindthegates.uk/contact
- group: company
  title: ''
  type: About
  url: https://mindthegates.uk/about
created: '2026-11-18'
description: Mind the Gates provides live level crossing status and forecasts across the United Kingdom. It aggregates open data from Network Rail and Translink, offering real‑time barrier crossing information, 30‑minute forecasts, and historical data. The service is openly licensed, aims to improve rail safety and passenger awareness, and includes an API for developers to integrate crossing data into apps, dashboards, and research projects.
image: https://mindthegates.uk/static/og-map.png
json_schemas:
- name: Crossing
  property_count: 13
  slug: mindthegates-uk-crossing
jsonld:
- class_count: 3
  name: Mindthegates Uk Context
  property_count: 18
  slug: mindthegates-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mindthegates.uk.
  name: Mind the Gates MCP Server
  slug: mindthegates-uk-mcp-yml
modified: '2026-11-18'
name: Mind the Gates
nav: Providers
network: true
overview: 'Mind the Gates publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Crossings API. Tagged areas include Transportation, Rail, Real-Time Data, Open Data, and United Kingdom.


  The Mind the Gates catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mind the Gates'' developer surface includes documentation, API reference, and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Mind the Gates API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 1
  slug: mindthegates-uk-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 13.3
      score: 23.9
      weight: 0.15
    base: 33.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Mind the Gates Domain Security
  slug: mindthegates-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mind the Gates Vulnerability Disclosure
  slug: mindthegates-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mindthegates-uk
tags:
- Transportation
- Rail
- Real-Time Data
- Open Data
- United Kingdom
- Safety
website: https://mindthegates.uk/
---
