---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Hackford Agentic Access
  operation_count: 30
  slug: hackforddata-com-agentic-access
  summary_line: 30 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Complaints API from Hackford — 1 operation(s) for complaints.
  name: Hackford Complaints API
  slug: hackforddata-com-complaints-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Enforcement API from Hackford — 1 operation(s) for enforcement.
  name: Hackford Enforcement API
  slug: hackforddata-com-enforcement-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Exports API from Hackford — 2 operation(s) for exports.
  name: Hackford Exports API
  slug: hackforddata-com-exports-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Firm types API from Hackford — 1 operation(s) for firm types.
  name: Hackford Firm types API
  slug: hackforddata-com-firm-types-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Firms API from Hackford — 5 operation(s) for firms.
  name: Hackford Firms API
  slug: hackforddata-com-firms-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The People API from Hackford — 1 operation(s) for people.
  name: Hackford People API
  slug: hackforddata-com-people-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Public API API from Hackford — 1 operation(s) for public api.
  name: Hackford Public API
  slug: hackforddata-com-public-api-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Relationships API from Hackford — 2 operation(s) for relationships.
  name: Hackford Relationships API
  slug: hackforddata-com-relationships-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Saved searches API from Hackford — 4 operation(s) for saved searches.
  name: Hackford Saved searches API
  slug: hackforddata-com-saved-searches-api
- baseURL: https://api.hackforddata.com/v1
  baseurl_source: declared
  description: The Watchlists API from Hackford — 6 operation(s) for watchlists.
  name: Hackford Watchlists API
  slug: hackforddata-com-watchlists-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/hackforddata-com/capabilities/hackforddata-com-capability-edges.yml
  title: Hackford Business Capability Map
  type: CapabilityMap
  url: capabilities/hackforddata-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hackforddata-com/agentic-access/hackforddata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hackforddata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hackforddata-com/plans/hackforddata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hackforddata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hackforddata-com/rules/hackforddata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hackforddata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hackforddata-com/json-ld/hackforddata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hackforddata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hackforddata-com/vocabulary/hackforddata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hackforddata-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hackforddata-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hackforddata-com/data-model/hackforddata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hackforddata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hackforddata-com/errors/hackforddata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hackforddata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hackforddata-com/conformance/hackforddata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackforddata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hackforddata-com/llms/hackforddata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackforddata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hackforddata-com/well-known/hackforddata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hackforddata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hackforddata-com/hosts/hackforddata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hackforddata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hackforddata-com/vendors/hackforddata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hackforddata-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hackforddata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hackforddata.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hackforddata.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://hackforddata.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hackforddata.com/
- group: auth
  href: https://artifacts.apis.io/hackforddata-com/authentication/hackforddata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hackforddata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hackforddata-com/security/hackforddata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackforddata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hackforddata.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hackforddata.com/.well-known/agent-skills/index.json
created: '2026-11-10'
description: Hackford offers a B2B data and intelligence platform that aggregates regulatory, permission and personnel information on financial services firms in the United Kingdom, United States, Luxembourg and the European Union. The service provides searchable firm identities, classifications, change alerts and API access for teams that sell to, consult for, or monitor regulated financial institutions.
image: https://hackforddata.com/hackford_logo.png
json_schemas:
- name: FirmDetail
  property_count: 11
  slug: hackforddata-com-firm-detail
- name: FirmExportResponse
  property_count: 8
  slug: hackforddata-com-firm-export-response
- name: FirmFosDecisionsResponse
  property_count: 8
  slug: hackforddata-com-firm-fos-decisions-response
- name: FirmPermissionsResponse
  property_count: 9
  slug: hackforddata-com-firm-permissions-response
- name: PublicApiSavedSearch
  property_count: 9
  slug: hackforddata-com-public-api-saved-search
- name: PublicApiWatchlist
  property_count: 10
  slug: hackforddata-com-public-api-watchlist
jsonld:
- class_count: 64
  name: Hackforddata Com Context
  property_count: 170
  slug: hackforddata-com-context
layout: provider
modified: '2026-11-10'
name: Hackford
nav: Providers
network: true
overview: 'Hackford publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Complaints API, Enforcement API, Exports API, and 7 more. Tagged areas include Data, Intelligence, Financial Services, Regulatory, and B2B.


  The Hackford catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hackford''s developer surface includes pricing, documentation, authentication, and 20 more developer resources.'
plans:
- name: Hackford Plans Pricing
  plan_count: 2
  slug: hackforddata-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Hackford API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 6
  slug: hackforddata-com-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 22.7
    discoverability: 85.7
    operational_transparency: 0.0
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hackforddata-com/hackforddata-com-2026-12-08T213720.png
security:
- kind: authentication
  name: Hackford Authentication
  slug: hackforddata-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Hackford Domain Security
  slug: hackforddata-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: hackforddata-com-create-run-watchlist
  slug: hackforddata-com-create-run-watchlist
  url: https://artifacts.apis.io/hackforddata-com/skills/hackforddata-com-create-run-watchlist.md
- name: hackforddata-com-resolve-and-retrieve-firm
  slug: hackforddata-com-resolve-and-retrieve-firm
  url: https://artifacts.apis.io/hackforddata-com/skills/hackforddata-com-resolve-and-retrieve-firm.md
slug: hackforddata-com
tags:
- Data
- Intelligence
- Financial Services
- Regulatory
- B2B
- Compliance
website: https://hackforddata.com/
---
