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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides mortgage calculator tools via a developer connector documentation site.
  name: HomeCalc API
  slug: homecalc-api
- description: 'HomeCalc.ca API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HomeCalc.ca API
  slug: homecalc-ca-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/homecalc-ca/rules/homecalc-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/homecalc-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/homecalc-ca/json-ld/homecalc-ca-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homecalc-ca-context.jsonld
- group: design
  href: https://artifacts.apis.io/homecalc-ca/vocabulary/homecalc-ca-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homecalc-ca-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homecalc-ca/data-model/homecalc-ca-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homecalc-ca-data-model.yml
- group: design
  href: https://artifacts.apis.io/homecalc-ca/conformance/homecalc-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homecalc-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homecalc-ca/llms/homecalc-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homecalc-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/homecalc-ca/mcp/homecalc-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/homecalc-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/homecalc-ca/hosts/homecalc-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homecalc-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/homecalc-ca/vendors/homecalc-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homecalc-ca-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://homecalc.ca/connector/docs
- group: auth
  href: https://artifacts.apis.io/homecalc-ca/security/homecalc-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homecalc-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homecalc.ca/
- group: company
  title: ''
  type: Blog
  url: https://homecalc.ca/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homecalc.ca/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homecalc.ca/terms
created: '2026-11-11'
description: HomeCalc.ca provides free Canadian real estate and mortgage calculators built from official CMHC, CRA, Bank of Canada, and provincial data. Based in Toronto, the service offers transparent, regularly updated tools for homeowners, buyers, and renters across Canada, helping users estimate mortgage payments, affordability, and property taxes with ease.
image: https://homecalc.ca/og-image.png
json_schemas:
- name: GetApiMcpResponse
  property_count: 5
  slug: homecalc-ca-get-api-mcp-response
- name: PostApiMcpResponse
  property_count: 5
  slug: homecalc-ca-post-api-mcp-response
jsonld:
- class_count: 2
  name: Homecalc Ca Context
  property_count: 5
  slug: homecalc-ca-context
layout: provider
mcp_servers:
- description: Remote MCP server at homecalc.ca.
  name: HomeCalc.ca MCP Server
  slug: homecalc-ca-mcp-yml
modified: '2026-11-11'
name: HomeCalc.ca
nav: Providers
network: true
overview: 'HomeCalc.ca is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Mortgage, Calculators, and Canada.


  The HomeCalc.ca catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HomeCalc.ca''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: HomeCalc.ca API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: homecalc-ca-rules
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homecalc-ca/homecalc-ca-2026-12-08T214856.png
security:
- kind: domain-security
  name: HomeCalc.ca Domain Security
  slug: homecalc-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homecalc-ca
tags:
- Company
- Real Estate
- Mortgage
- Calculators
- Canada
website: https://homecalc.ca/
---
