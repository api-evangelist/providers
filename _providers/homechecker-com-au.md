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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only HTTP access to the same professionally authored Australian residential-property guide snapshot exposed by the Homechecker MCP server.
  name: Homechecker Guides Read API
  slug: homechecker-guides-read-api
- baseURL: https://mcp.homechecker.com.au
  baseurl_source: declared
  description: Read-only HTTP access to the same professionally authored Australian residential-property guide snapshot exposed by the Homechecker MCP server.
  name: Homechecker Guides Read API API
  slug: homechecker-guides-read-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/rules/homechecker-com-au-rules.yml
  title: ''
  type: Spectral
  url: rules/homechecker-com-au-rules.yml
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/json-ld/homechecker-com-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/homechecker-com-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/vocabulary/homechecker-com-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/homechecker-com-au-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/conformance/homechecker-com-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/homechecker-com-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/homechecker-com-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/data-model/homechecker-com-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/homechecker-com-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/homechecker-com-au/errors/homechecker-com-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/homechecker-com-au-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/homechecker-com-au/llms/homechecker-com-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homechecker-com-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/homechecker-com-au/mcp/homechecker-com-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/homechecker-com-au-mcp.yml
- group: auth
  href: https://artifacts.apis.io/homechecker-com-au/well-known/homechecker-com-au-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/homechecker-com-au-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/homechecker-com-au/well-known/homechecker-com-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/homechecker-com-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/homechecker-com-au/hosts/homechecker-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homechecker-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/homechecker-com-au/vendors/homechecker-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homechecker-com-au-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://homechecker.com.au/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://homechecker.com.au/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://homechecker.com.au/guides
- group: docs
  title: ''
  type: APIReference
  url: https://homechecker.com.au/llms.txt
- group: auth
  href: https://artifacts.apis.io/homechecker-com-au/security/homechecker-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homechecker-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homechecker.com.au/
created: '2026-11-11'
description: Homechecker provides independent residential property condition assessments across Australia. It offers detailed reports on repair exposure, due diligence, and maintenance planning for homeowners, buyers, and real‑estate professionals. Services are delivered online with fast turnaround and transparent pricing.
image: https://homechecker.com.au/og-homechecker.jpg
json_schemas:
- name: ChecklistResponse
  property_count: 1
  slug: homechecker-com-au-checklist-response
- name: GuideResponse
  property_count: 1
  slug: homechecker-com-au-guide-response
- name: GuidesResponse
  property_count: 3
  slug: homechecker-com-au-guides-response
- name: SearchResponse
  property_count: 5
  slug: homechecker-com-au-search-response
jsonld:
- class_count: 16
  name: Homechecker Com Au Context
  property_count: 56
  slug: homechecker-com-au-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.homechecker.com.au.
  name: Homechecker MCP Server
  slug: homechecker-com-au-mcp-yml
modified: '2026-11-11'
name: Homechecker
nav: Providers
network: true
overview: 'Homechecker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Guides Read API API, and 1 more. Tagged areas include Real Estate, Property Assessment, Australia, Home Inspection, and Residential.


  The Homechecker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Homechecker''s developer surface includes documentation, API reference, and 17 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Homechecker API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: homechecker-com-au-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 22.6
    discoverability: 85.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/homechecker-com-au/homechecker-com-au-2026-12-08T214859.png
security:
- kind: domain-security
  name: Homechecker Domain Security
  slug: homechecker-com-au-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: list-guides
  slug: homechecker-com-au-listguides
  url: https://artifacts.apis.io/homechecker-com-au/skills/homechecker-com-au-listguides.md
slug: homechecker-com-au
tags:
- Real Estate
- Property Assessment
- Australia
- Home Inspection
- Residential
website: https://homechecker.com.au/
---
