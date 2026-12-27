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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HireHouse Agentic Access
  operation_count: 3
  slug: hirehouse-xyz-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Read‑only public jobs API providing search and job detail endpoints.
  name: HireHouse Public Jobs API
  slug: hirehouse-public-jobs-api
- baseURL: https://hirehouse.xyz/api/public
  baseurl_source: declared
  description: The Jobs API from HireHouse — 3 operation(s) for jobs.
  name: HireHouse Jobs API
  slug: hirehouse-xyz-jobs-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/hirehouse-xyz/capabilities/hirehouse-xyz-capability-edges.yml
  title: HireHouse Business Capability Map
  type: CapabilityMap
  url: capabilities/hirehouse-xyz-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://hirehouse.xyz/docs/languages
- group: agent
  href: https://artifacts.apis.io/hirehouse-xyz/agentic-access/hirehouse-xyz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hirehouse-xyz-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/rules/hirehouse-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/hirehouse-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/json-ld/hirehouse-xyz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hirehouse-xyz-context.jsonld
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/vocabulary/hirehouse-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hirehouse-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/data-model/hirehouse-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hirehouse-xyz-data-model.yml
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/errors/hirehouse-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hirehouse-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hirehouse-xyz/conformance/hirehouse-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hirehouse-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hirehouse-xyz/llms/hirehouse-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirehouse-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/hirehouse-xyz/mcp/hirehouse-xyz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hirehouse-xyz-mcp.yml
- group: other
  href: https://artifacts.apis.io/hirehouse-xyz/hosts/hirehouse-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirehouse-xyz-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://hirehouse.xyz/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://hirehouse.xyz/changelog
- group: auth
  href: https://artifacts.apis.io/hirehouse-xyz/authentication/hirehouse-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hirehouse-xyz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hirehouse-xyz/security/hirehouse-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirehouse-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirehouse.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hirehouse.xyz/developers
- group: docs
  title: ''
  type: Documentation
  url: https://hirehouse.xyz/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hirehouse.xyz/api/public/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://hirehouse.xyz/support
- group: company
  title: ''
  type: Blog
  url: https://hirehouse.xyz/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hirehouse.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hirehouse.xyz/terms
created: '2026-11-12'
description: HireHouse is a job board platform operating in the UAE and India, offering a read‑only public API that lists open roles across multiple countries. Applicants can apply for free, and every application is weighed on merit with a guaranteed response. The service provides an MCP server for AI assistants, a Jobs REST API, and comprehensive documentation without requiring authentication.
jsonld:
- class_count: 4
  name: Hirehouse Xyz Context
  property_count: 19
  slug: hirehouse-xyz-context
layout: provider
mcp_servers:
- description: Remote MCP server at hirehouse.xyz.
  name: HireHouse MCP Server
  slug: hirehouse-xyz-mcp-yml
modified: '2026-11-12'
name: HireHouse
nav: Providers
network: true
overview: 'HireHouse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Public Jobs API and Jobs API. Tagged areas include Job Board, Hiring, AI Interview, Fast Track, and United Arab Emirates.


  The HireHouse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HireHouse''s developer surface includes getting-started guide, changelog, authentication, documentation, API reference, support, engineering blog, and 17 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: HireHouse API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: hirehouse-xyz-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 43.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
    - mena
    - middle-east
  previous_composite: 44.1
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
screenshot: https://apis.io/screenshots/hirehouse-xyz/hirehouse-xyz-2026-12-08T214742.png
security:
- kind: authentication
  name: HireHouse Authentication
  slug: hirehouse-xyz-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HireHouse Domain Security
  slug: hirehouse-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirehouse-xyz
tags:
- Job Board
- Hiring
- AI Interview
- Fast Track
- United Arab Emirates
- India
website: https://hirehouse.xyz/
---
