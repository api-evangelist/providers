---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FindDoc Agentic Access
  operation_count: 15
  slug: finddoc-ca-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://www.finddoc.ca/api/v1
  baseurl_source: declared
  description: Clinic search, detail, reviews, and signals.
  name: FindDoc Clinics API
  slug: finddoc-ca-clinics-api
- baseURL: https://www.finddoc.ca/api/v1
  baseurl_source: declared
  description: Doctor search and detail by CPSO number.
  name: FindDoc Doctors API
  slug: finddoc-ca-doctors-api
- baseURL: https://www.finddoc.ca/api/v1
  baseurl_source: declared
  description: Liveness and readiness.
  name: FindDoc Health API
  slug: finddoc-ca-health-api
- baseURL: https://www.finddoc.ca/api/v1
  baseurl_source: declared
  description: Supported specialties and languages.
  name: FindDoc Metadata API
  slug: finddoc-ca-metadata-api
- baseURL: https://www.finddoc.ca/api/v1
  baseurl_source: declared
  description: Specialist clinic search.
  name: FindDoc Specialists API
  slug: finddoc-ca-specialists-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/finddoc-ca/agentic-access/finddoc-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finddoc-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/finddoc-ca/rules/finddoc-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/finddoc-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/finddoc-ca/vocabulary/finddoc-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finddoc-ca-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finddoc-ca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finddoc-ca/conventions/finddoc-ca-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finddoc-ca-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finddoc-ca/authentication/finddoc-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finddoc-ca-authentication.yml
- group: design
  href: https://artifacts.apis.io/finddoc-ca/errors/finddoc-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finddoc-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finddoc-ca/conformance/finddoc-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finddoc-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finddoc-ca/llms/finddoc-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finddoc-ca-llms.txt
- group: build
  href: https://artifacts.apis.io/finddoc-ca/mcp/finddoc-ca-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/finddoc-ca-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finddoc-ca/mcp/finddoc-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finddoc-ca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finddoc-ca/well-known/finddoc-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finddoc-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/finddoc-ca/hosts/finddoc-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finddoc-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/finddoc-ca/vendors/finddoc-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finddoc-ca-vendors.yml
- group: build
  href: https://artifacts.apis.io/finddoc-ca/packages/finddoc-ca-packages.yml
  title: ''
  type: SDKs
  url: packages/finddoc-ca-packages.yml
- group: build
  href: https://artifacts.apis.io/finddoc-ca/packages/finddoc-ca-packages.yml
  title: ''
  type: Packages
  url: packages/finddoc-ca-packages.yml
- group: auth
  href: https://artifacts.apis.io/finddoc-ca/security/finddoc-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finddoc-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finddoc.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://www.finddoc.ca/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.finddoc.ca/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.finddoc.ca/developers
- group: operate
  title: ''
  type: Support
  url: https://www.finddoc.ca/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finddoc.ca
created: '2026-11-08'
description: FindDoc provides a structured REST API and MCP access to Greater Toronto Area doctors, specialists, clinics, languages, availability signals, and data freshness. It complements the CPSO physician-registration source with additional data such as clinic reviews, language support, and real-time availability, offering best‑effort freshness reporting and encouraging users to confirm details directly with clinics.
layout: provider
mcp_servers:
- description: Remote MCP server at www.finddoc.ca requiring an API key.
  name: FindDoc MCP Server
  slug: finddoc-ca-mcp-yml
modified: '2026-11-08'
name: FindDoc
nav: Providers
network: true
overview: 'FindDoc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Clinics API, Doctors API, Health API, and 2 more. Tagged areas include Healthcare, Doctors, Clinics, and Canada.


  The FindDoc catalog on APIs.io includes 1 Spectral governance ruleset.


  FindDoc''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, and 17 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: FindDoc API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 5
  slug: finddoc-ca-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 12.1
      score: 9.1
      weight: 0.15
    base: 38.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.7
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 57.4
    discoverability: 63.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: FindDoc Authentication
  slug: finddoc-ca-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FindDoc Domain Security
  slug: finddoc-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: finddoc-ca
tags:
- Healthcare
- Doctors
- Clinics
- Canada
website: https://finddoc.ca/
---
