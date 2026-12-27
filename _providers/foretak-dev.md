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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Foretak.dev Agentic Access
  operation_count: 12
  slug: foretak-dev-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.foretak.dev
  baseurl_source: declared
  description: Look up, search and compute filing deadlines for one registered entity.
  name: Foretak.dev Companies API
  slug: foretak-dev-companies-api
- baseURL: https://api.foretak.dev
  baseurl_source: declared
  description: Discover what this service supports and whether it is up.
  name: Foretak.dev Meta API
  slug: foretak-dev-meta-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/foretak-dev/capabilities/foretak-dev-capability-edges.yml
  title: Foretak.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/foretak-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/foretak-dev/agentic-access/foretak-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foretak-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foretak-dev/rules/foretak-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/foretak-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/foretak-dev/json-ld/foretak-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foretak-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/foretak-dev/vocabulary/foretak-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foretak-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/foretak-dev/data-model/foretak-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foretak-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/foretak-dev/errors/foretak-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foretak-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foretak-dev/conformance/foretak-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foretak-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foretak-dev/llms/foretak-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foretak-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/foretak-dev/well-known/foretak-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foretak-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/foretak-dev/hosts/foretak-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foretak-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/foretak-dev/security/foretak-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foretak-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foretak.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://api.foretak.dev/llms.txt
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/foretak/registry-mcp
- group: operate
  title: ''
  type: StatusPage
  url: https://api.foretak.dev/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.foretak.dev/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.foretak.dev/legal/terms
created: '2026-11-08'
description: Foretak.dev provides an MCP server and REST API over the company registers of the UK, Norway and Sweden. It offers a unified JSON shape for company data, exposing details such as registration numbers, status, and filings across these jurisdictions. The service aims to simplify cross‑border company lookups for developers and businesses, delivering consistent responses and comprehensive metadata about each entity.
image: https://api.foretak.dev/icon.png
json_schemas:
- name: CompanyReport
  property_count: 62
  slug: foretak-dev-company-report
- name: CountriesResponse
  property_count: 1
  slug: foretak-dev-countries-response
- name: DeadlineReport
  property_count: 8
  slug: foretak-dev-deadline-report
- name: HealthResponse
  property_count: 3
  slug: foretak-dev-health-response
- name: SearchResult
  property_count: 9
  slug: foretak-dev-search-result
- name: ValidationResult
  property_count: 9
  slug: foretak-dev-validation-result
jsonld:
- class_count: 32
  name: Foretak Dev Context
  property_count: 194
  slug: foretak-dev-context
layout: provider
modified: '2026-11-08'
name: Foretak.dev
nav: Providers
network: true
overview: 'Foretak.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Companies API and Meta API. Tagged areas include Company, Registry, Norway, United Kingdom, and Sweden.


  The Foretak.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Foretak.dev''s developer surface includes documentation and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Foretak.dev API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 3
  slug: foretak-dev-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 39.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    - sweden
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/foretak-dev/foretak-dev-2026-12-08T210427.png
security:
- kind: domain-security
  name: Foretak.dev Domain Security
  slug: foretak-dev-domain-security
  summary_line: TLSv1.3
slug: foretak-dev
tags:
- Company
- Registry
- Norway
- United Kingdom
- Sweden
website: https://foretak.dev/
---
