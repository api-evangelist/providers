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
  band_gated_from: agent-native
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Travel Rules Hub Agentic Access
  operation_count: 3
  slug: travelruleshub-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://travelruleshub-mcp.pages.dev
  baseurl_source: declared
  description: Read-only REST API returning the verified travel rules (each with sources and verification date) and the dated change log, same live data as the rules.json dataset.
  name: Travel Rules Hub API
  slug: travelruleshub-com-api
- description: Anonymous remote MCP server exposing tools to list and get verified travel rules, list changes, and calculate Nepal trek permit costs.
  name: Travel Rules Hub MCP Server
  slug: travelruleshub-com-mcp
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/travelruleshub-com/agentic-access/travelruleshub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/travelruleshub-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/rules/travelruleshub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/travelruleshub-com-rules.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/json-ld/travelruleshub-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/travelruleshub-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/vocabulary/travelruleshub-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/travelruleshub-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/data-model/travelruleshub-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/travelruleshub-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/conventions/travelruleshub-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/travelruleshub-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/errors/travelruleshub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/travelruleshub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/travelruleshub-com/conformance/travelruleshub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/travelruleshub-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/travelruleshub-com/overlays/travelruleshub-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/travelruleshub-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/travelruleshub-com/llms/travelruleshub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/travelruleshub-com-llms.txt
- group: build
  href: https://artifacts.apis.io/travelruleshub-com/mcp/travelruleshub-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/travelruleshub-com-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/travelruleshub-com/hosts/travelruleshub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/travelruleshub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/travelruleshub-com/vendors/travelruleshub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/travelruleshub-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/travelruleshub-com/security/travelruleshub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelruleshub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://travelruleshub.com
- group: docs
  title: ''
  type: Documentation
  url: https://travelruleshub.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://travelruleshub.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://travelruleshub.com/changelog/
- group: operate
  title: ''
  type: Support
  url: https://travelruleshub.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://travelruleshub.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travelruleshub.com/privacy/
- group: other
  title: ''
  type: Dataset
  url: https://travelruleshub.com/data/rules.json
created: '2026-12-18'
description: 'Travel Rules Hub is an independent information service publishing hand-written, dual-source-verified travel rules: Nepal trekking permits (TIMS, park entry and restricted-area fees for Everest Base Camp, Annapurna, Manaslu, Langtang, Upper Mustang and Upper Dolpo) with a permit-fee calculator, Sri Lanka ETA rules, and Rwanda and Uganda gorilla permits. Every rule carries its official sources and last-verified date. It publishes the rules as a dataset (rules.json), a read-only public REST API described in OpenAPI 3.0.3, an llms.txt, and an anonymous remote MCP server.'
json_schemas:
- name: ChangesResponse
  property_count: 3
  slug: travelruleshub-com-changes-response
- name: Rule
  property_count: 6
  slug: travelruleshub-com-rule
- name: RulesResponse
  property_count: 7
  slug: travelruleshub-com-rules-response
jsonld:
- class_count: 5
  name: Travelruleshub Com Context
  property_count: 18
  slug: travelruleshub-com-context
layout: provider
mcp_servers:
- description: Remote MCP server advertised on its own host root page ("MCP endpoint - POST /mcp on this host"). Anonymous initialize returned serverInfo travelruleshub 1.0.1, protocolVersion 2025-06-18; anonymous t
  name: Travel Rules Hub MCP server
  slug: travel-rules-hub-mcp-server
modified: '2026-12-18'
name: Travel Rules Hub
nav: Providers
network: true
overview: 'Travel Rules Hub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Travel, Travel Rules, Permits, Visa, and Tourism.


  The Travel Rules Hub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Travel Rules Hub''s developer surface includes documentation, engineering blog, changelog, support, and 18 more developer resources.'
plans:
- name: Travel Rules Hub Plans Pricing
  plan_count: 0
  slug: travelruleshub-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Travel Rules Hub Rate Limits
  slug: travelruleshub-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Travel Rules Hub API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: travelruleshub-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 13.3
      score: 13.4
      weight: 0.15
    base: 35.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.02
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 16.3
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Travel Rules Hub Domain Security
  slug: travelruleshub-com-domain-security
  summary_line: TLSv1.3
slug: travelruleshub-com
tags:
- Travel
- Travel Rules
- Permits
- Visa
- Tourism
- Open Data
- MCP
website: https://travelruleshub.com
---
