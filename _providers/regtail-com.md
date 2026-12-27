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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RegTail Agentic Access
  operation_count: 9
  slug: regtail-com-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- baseURL: https://regtail.com
  baseurl_source: declared
  description: The Account API from RegTail — 1 operation(s) for account.
  name: RegTail Account API
  slug: regtail-com-account-api
- baseURL: https://regtail.com
  baseurl_source: declared
  description: The Checks API from RegTail — 4 operation(s) for checks.
  name: RegTail Checks API
  slug: regtail-com-checks-api
- baseURL: https://regtail.com
  baseurl_source: declared
  description: The MOT Index API from RegTail — 2 operation(s) for mot index.
  name: RegTail MOT Index API
  slug: regtail-com-mot-index-api
- baseURL: https://regtail.com
  baseurl_source: declared
  description: The Sandbox API from RegTail — 2 operation(s) for sandbox.
  name: RegTail Sandbox API
  slug: regtail-com-sandbox-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/regtail-com/capabilities/regtail-com-capability-edges.yml
  title: RegTail Business Capability Map
  type: CapabilityMap
  url: capabilities/regtail-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/regtail-com/agentic-access/regtail-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/regtail-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/regtail-com/rules/regtail-com-rules.yml
  title: ''
  type: Spectral
  url: rules/regtail-com-rules.yml
- group: design
  href: https://artifacts.apis.io/regtail-com/json-ld/regtail-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/regtail-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/regtail-com/vocabulary/regtail-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/regtail-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/regtail-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/regtail-com/data-model/regtail-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regtail-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/regtail-com/security/regtail-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/regtail-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/regtail-com/authentication/regtail-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regtail-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/regtail-com/errors/regtail-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/regtail-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/regtail-com/conformance/regtail-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regtail-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/regtail-com/llms/regtail-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regtail-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/regtail-com/mcp/regtail-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/regtail-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/regtail-com/well-known/regtail-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/regtail-com-security.txt
- group: agent
  href: https://artifacts.apis.io/regtail-com/well-known/regtail-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/regtail-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/regtail-com/hosts/regtail-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/regtail-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/regtail-com/vendors/regtail-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/regtail-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/regtail-com/security/regtail-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/regtail-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/regtail-com/security/regtail-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regtail-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regtail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://regtail.com/docs/agents
- group: docs
  title: ''
  type: APIReference
  url: https://regtail.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://regtail.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regtail.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regtail.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://regtail.com/blog
- group: operate
  title: ''
  type: Support
  url: https://regtail.com/contact
created: '2026-11-22'
description: RegTail provides free and paid MOT checks, used car history reports, and related vehicle data services for UK car buyers. Operated by Hashlock Dynamics Ltd trading as OpenMake, RegTail aggregates DVSA MOT and DVLA records to help users verify vehicle condition, mileage, and potential issues before purchase. The platform offers API access for developers to integrate vehicle checks into applications, along with guides, pricing, and support resources.
image: https://regtail.com/og.jpg
json_schemas:
- name: Advice
  property_count: 10
  slug: regtail-com-advice
- name: Credits
  property_count: 4
  slug: regtail-com-credits
- name: PhotoIn
  property_count: 1
  slug: regtail-com-photo-in
- name: PlateInfo
  property_count: 6
  slug: regtail-com-plate-info
- name: VehicleReport
  property_count: 14
  slug: regtail-com-vehicle-report
jsonld:
- class_count: 10
  name: Regtail Com Context
  property_count: 44
  slug: regtail-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at regtail.com.
  name: RegTail MCP Server
  slug: regtail-com-mcp-yml
modified: '2026-11-22'
name: RegTail
nav: Providers
network: true
overview: 'RegTail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Checks API, MOT Index API, and 1 more. Tagged areas include MOT, Used Car History, and Vehicle Checks.


  The RegTail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RegTail''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, support, and 21 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: RegTail API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: regtail-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.46
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 36.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RegTail Authentication
  slug: regtail-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RegTail Domain Security
  slug: regtail-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: RegTail Vulnerability Disclosure
  slug: regtail-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: regtail-com-check-vehicle-by-plate
  slug: regtail-com-check-vehicle-by-plate
  url: https://artifacts.apis.io/regtail-com/skills/regtail-com-check-vehicle-by-plate.md
slug: regtail-com
tags:
- MOT
- Used Car History
- Vehicle Checks
website: https://regtail.com/
---
