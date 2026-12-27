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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Portravo Agentic Access
  operation_count: 12
  slug: portravo-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://portravo.com/api/v1
  baseurl_source: declared
  description: The Metros API from Portravo — 1 operation(s) for metros.
  name: Portravo Metros API
  slug: portravo-com-metros-api
- baseURL: https://portravo.com/api/v1
  baseurl_source: declared
  description: The Projects API from Portravo — 10 operation(s) for projects.
  name: Portravo Projects API
  slug: portravo-com-projects-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/portravo-com/capabilities/portravo-com-capability-edges.yml
  title: Portravo Business Capability Map
  type: CapabilityMap
  url: capabilities/portravo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/portravo-com/agentic-access/portravo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/portravo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/portravo-com/plans/portravo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portravo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/rules/portravo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/portravo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/json-ld/portravo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/portravo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/portravo-com/vocabulary/portravo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/portravo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/data-model/portravo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/portravo-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/portravo-com/changelog/portravo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portravo-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/conventions/portravo-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/portravo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/conventions/portravo-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/portravo-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/errors/portravo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/portravo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/portravo-com/conformance/portravo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portravo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/portravo-com/llms/portravo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portravo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/portravo-com/a2a/portravo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/portravo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/portravo-com/mcp/portravo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/portravo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/portravo-com/well-known/portravo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/portravo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/portravo-com/hosts/portravo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/portravo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/portravo-com/vendors/portravo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/portravo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://portravo.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://portravo.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://portravo.com/changelog
- group: auth
  href: https://artifacts.apis.io/portravo-com/authentication/portravo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/portravo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/portravo-com/security/portravo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portravo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portravo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://portravo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portravo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portravo.com/privacy
created: '2026-11-21'
description: Portravo provides construction takeoff and estimating software that transforms plan‑set PDFs into reviewed, priced bids for small U.S. contractors and trade subcontractors. The platform automates quantity takeoffs, material and labor pricing, and offers a live beta for real‑time quoting, aiming to streamline the bidding process and improve estimate accuracy.
image: https://portravo.com/opengraph-image
json_schemas:
- name: ExtractionResult
  property_count: 4
  slug: portravo-com-extraction-result
- name: OwnedTakeoff
  property_count: 6
  slug: portravo-com-owned-takeoff
- name: PlanAttached
  property_count: 2
  slug: portravo-com-plan-attached
- name: PlanUploadGrant
  property_count: 9
  slug: portravo-com-plan-upload-grant
- name: ProjectCreated
  property_count: 3
  slug: portravo-com-project-created
- name: ProjectList
  property_count: 2
  slug: portravo-com-project-list
jsonld:
- class_count: 15
  name: Portravo Com Context
  property_count: 48
  slug: portravo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at portravo.com requiring OAuth.
  name: Portravo MCP Server
  slug: portravo-com-mcp-yml
modified: '2026-11-21'
name: Portravo
nav: Providers
network: true
overview: 'Portravo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Metros API and Projects API. Tagged areas include Company, Construction, Estimating, Software-as-a-Service, and Contractors.


  The Portravo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Portravo''s developer surface includes changelog, documentation, authentication, pricing, and 23 more developer resources.'
plans:
- name: Portravo Plans Pricing
  plan_count: 5
  slug: portravo-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Portravo API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 5
  slug: portravo-com-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Portravo Authentication
  slug: portravo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Portravo Domain Security
  slug: portravo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: portravo-com
tags:
- Company
- Construction
- Estimating
- Software-as-a-Service
- Contractors
website: https://portravo.com/
---
