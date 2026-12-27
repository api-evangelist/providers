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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LandLens Agentic Access
  operation_count: 6
  slug: getlandlens-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://api.getlandlens.com
  baseurl_source: declared
  description: The Colleges API from LandLens — 2 operation(s) for colleges.
  name: LandLens Colleges API
  slug: getlandlens-com-colleges-api
- baseURL: https://api.getlandlens.com
  baseurl_source: declared
  description: The Landlords API from LandLens — 1 operation(s) for landlords.
  name: LandLens Landlords API
  slug: getlandlens-com-landlords-api
- baseURL: https://api.getlandlens.com
  baseurl_source: declared
  description: The Properties API from LandLens — 3 operation(s) for properties.
  name: LandLens Properties API
  slug: getlandlens-com-properties-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/getlandlens-com/capabilities/getlandlens-com-capability-edges.yml
  title: LandLens Business Capability Map
  type: CapabilityMap
  url: capabilities/getlandlens-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getlandlens-com/agentic-access/getlandlens-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getlandlens-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/getlandlens-com/rules/getlandlens-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getlandlens-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getlandlens-com/json-ld/getlandlens-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlandlens-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlandlens-com/vocabulary/getlandlens-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlandlens-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getlandlens-com/data-model/getlandlens-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlandlens-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://getlandlens.com/privacy
- group: design
  href: https://artifacts.apis.io/getlandlens-com/errors/getlandlens-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getlandlens-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getlandlens-com/conformance/getlandlens-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlandlens-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlandlens-com/llms/getlandlens-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlandlens-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getlandlens-com/a2a/getlandlens-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getlandlens-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/getlandlens-com/mcp/getlandlens-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getlandlens-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getlandlens-com/mcp/getlandlens-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getlandlens-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/getlandlens-com/well-known/getlandlens-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getlandlens-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getlandlens-com/well-known/getlandlens-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getlandlens-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getlandlens-com/hosts/getlandlens-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlandlens-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlandlens-com/vendors/getlandlens-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlandlens-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://getlandlens.com/press
- group: auth
  href: https://artifacts.apis.io/getlandlens-com/authentication/getlandlens-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlandlens-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getlandlens-com/security/getlandlens-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getlandlens-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getlandlens-com/security/getlandlens-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlandlens-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlandlens.com/
- group: company
  title: ''
  type: About
  url: https://getlandlens.com/about
- group: operate
  title: ''
  type: Support
  url: https://getlandlens.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getlandlens.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlandlens.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getlandlens.com/.well-known/skills/index.json
created: '2026-11-09'
description: LandLens provides verified tenant reviews, city inspection records, and court eviction filings for over 71,000 college rentals across 18 states. The free service helps students assess landlords before signing a lease, offering searchable data, property histories, and community insights to promote transparent renting.
image: https://getlandlens.com/og/home
json_schemas:
- name: College
  property_count: 4
  slug: getlandlens-com-college
- name: Property
  property_count: 12
  slug: getlandlens-com-property
- name: PropertySummary
  property_count: 9
  slug: getlandlens-com-property-summary
- name: Review
  property_count: 11
  slug: getlandlens-com-review
jsonld:
- class_count: 4
  name: Getlandlens Com Context
  property_count: 25
  slug: getlandlens-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.getlandlens.com.
  name: LandLens MCP Server
  slug: getlandlens-com-mcp-yml
modified: '2026-11-09'
name: LandLens
nav: Providers
network: true
overview: 'LandLens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Colleges API, Landlords API, and Properties API. Tagged areas include Real Estate, Student Housing, Data Platform, and Reviews.


  The LandLens catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LandLens'' developer surface includes authentication, support, and 25 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: LandLens API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 1
  slug: getlandlens-com-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 35.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 22.6
    discoverability: 78.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/getlandlens-com/getlandlens-com-2026-12-08T212110.png
security:
- kind: authentication
  name: LandLens Authentication
  slug: getlandlens-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LandLens Domain Security
  slug: getlandlens-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LandLens Vulnerability Disclosure
  slug: getlandlens-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getlandlens-com
tags:
- Real Estate
- Student Housing
- Data Platform
- Reviews
website: https://getlandlens.com/
---
