---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: wcway Agentic Access
  operation_count: 13
  slug: wcway-com-agentic-access
  summary_line: 13 operations · 10 acting
api_count: 1
apis:
- baseURL: https://wcway.com
  baseurl_source: declared
  description: The Billing API from wcway — 3 operation(s) for billing.
  name: wcway Billing API
  slug: wcway-com-billing-api
- baseURL: https://wcway.com
  baseurl_source: declared
  description: The Partner API from wcway — 1 operation(s) for partner.
  name: wcway Partner API
  slug: wcway-com-partner-api
- baseURL: https://wcway.com
  baseurl_source: declared
  description: The Submissions API from wcway — 1 operation(s) for submissions.
  name: wcway Submissions API
  slug: wcway-com-submissions-api
- baseURL: https://wcway.com
  baseurl_source: declared
  description: The Toilets API from wcway — 8 operation(s) for toilets.
  name: wcway Toilets API
  slug: wcway-com-toilets-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/wcway-com/capabilities/wcway-com-capability-edges.yml
  title: wcway Business Capability Map
  type: CapabilityMap
  url: capabilities/wcway-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wcway-com/agentic-access/wcway-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wcway-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wcway-com/rules/wcway-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wcway-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wcway-com/json-ld/wcway-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wcway-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wcway-com/vocabulary/wcway-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wcway-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wcway-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wcway-com/data-model/wcway-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wcway-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/wcway-com/authentication/wcway-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wcway-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/wcway-com/errors/wcway-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wcway-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wcway-com/conformance/wcway-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wcway-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wcway-com/llms/wcway-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wcway-com-llms.txt
- group: build
  href: https://artifacts.apis.io/wcway-com/mcp/wcway-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/wcway-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wcway-com/mcp/wcway-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wcway-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wcway-com/well-known/wcway-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wcway-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wcway-com/hosts/wcway-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wcway-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wcway-com/vendors/wcway-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wcway-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wcway.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wcway.com/privacy
- group: start
  title: ''
  type: Login
  url: https://wcway.com/login
- group: auth
  href: https://artifacts.apis.io/wcway-com/security/wcway-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wcway-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wcway.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wcway.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://wcway.com/openapi.json
- group: agent
  title: ''
  type: MCPServerCard
  url: https://wcway.com/.well-known/mcp/server-card.json
- group: auth
  title: ''
  type: Authentication
  url: https://wcway.com/auth.md
created: '2026-11-28'
description: wcway provides a free, open-access service that helps users locate nearby public toilets, restrooms, and washrooms worldwide. Leveraging open data from OpenStreetMap and community contributions, the platform offers real-time information on accessibility, opening hours, and usage rules without requiring any account or sign‑up. It also supports AI agents and developers through an open HTTP API and MCP server, enabling seamless integration into applications and voice assistants. The service aims to improve public hygiene and accessibility by making toilet locations easy to find for everyone, including travelers, people with disabilities, and those seeking quick restroom solutions.
image: https://wcway.com/og-en.png
json_schemas:
- name: AreaResult
  property_count: 4
  slug: wcway-com-area-result
- name: FindResult
  property_count: 7
  slug: wcway-com-find-result
- name: ToiletResult
  property_count: 3
  slug: wcway-com-toilet-result
jsonld:
- class_count: 5
  name: Wcway Com Context
  property_count: 18
  slug: wcway-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at wcway.com.
  name: wcway MCP Server
  slug: wcway-com-mcp-yml
modified: '2026-11-28'
name: wcway
nav: Providers
network: true
overview: 'wcway publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Partner API, Submissions API, and 1 more. Tagged areas include Public Toilets, Open Data, and Developer API.


  The wcway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  wcway''s developer surface includes authentication, documentation, API reference, and 22 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: wcway API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 2
  slug: wcway-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 69.9
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: wcway Authentication
  slug: wcway-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: wcway Domain Security
  slug: wcway-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: wcway-com-submit-and-rate-toilet
  slug: wcway-com-submit-and-rate-toilet
  url: https://artifacts.apis.io/wcway-com/skills/wcway-com-submit-and-rate-toilet.md
slug: wcway-com
tags:
- Public Toilets
- Open Data
- Developer API
website: https://wcway.com/
---
