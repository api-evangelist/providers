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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HeySale provides an AI-powered digital salesperson API documented at the developer portal.
  name: HeySale API
  slug: heysale-api
- description: 'HeySale API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HeySale API
  slug: hey-sale-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/hey-sale/rules/hey-sale-rules.yml
  title: ''
  type: Spectral
  url: rules/hey-sale-rules.yml
- group: design
  href: https://artifacts.apis.io/hey-sale/json-ld/hey-sale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hey-sale-context.jsonld
- group: design
  href: https://artifacts.apis.io/hey-sale/vocabulary/hey-sale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hey-sale-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hey-sale/data-model/hey-sale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hey-sale-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hey-sale/security/hey-sale-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hey-sale-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hey-sale/conformance/hey-sale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hey-sale-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hey-sale/llms/hey-sale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hey-sale-llms.txt
- group: agent
  href: https://artifacts.apis.io/hey-sale/mcp/hey-sale-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hey-sale-mcp.yml
- group: other
  href: https://artifacts.apis.io/hey-sale/hosts/hey-sale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hey-sale-hosts.yml
- group: other
  href: https://artifacts.apis.io/hey-sale/vendors/hey-sale-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hey-sale-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://hey.sale/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://hey.sale/status
- group: auth
  href: https://artifacts.apis.io/hey-sale/security/hey-sale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hey-sale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hey-sale/security/hey-sale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hey-sale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hey.sale/
- group: docs
  title: ''
  type: Documentation
  url: https://hey.sale/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://hey.sale/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hey.sale/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hey.sale/privacy
- group: operate
  title: ''
  type: Support
  url: https://hey.sale/security
coverage:
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://hey.sale/developers
  - status: 200
    url: https://hey.sale/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HeySale provides an AI-powered digital salesperson that can be embedded on any website to engage visitors in real‑time conversations, qualify leads, and drive conversions. The platform offers customizable AI agents with multiple personalities and moods, integrates with popular website builders, and charges per conversation minute with a free trial. It targets B2B SaaS, manufacturing, professional services, and other industries seeking automated sales assistance.
image: https://hey.sale/__l5e/assets-v1/3ced068d-8c16-40b4-b258-acbcff985388/heysale-share.jpg
json_schemas:
- name: GetApiPublicV1IntegrationsSalespeopleIdInstallationResponse
  property_count: 3
  slug: hey-sale-get-api-public-v1-integrations-salespeople-id-installation-response
- name: GetApiPublicV1IntegrationsSalespeopleIdResponse
  property_count: 1
  slug: hey-sale-get-api-public-v1-integrations-salespeople-id-response
- name: GetApiPublicV1IntegrationsSalespeopleIdResultsResponse
  property_count: 3
  slug: hey-sale-get-api-public-v1-integrations-salespeople-id-results-response
- name: GetApiPublicV1LeadsIdResponse
  property_count: 5
  slug: hey-sale-get-api-public-v1-leads-id-response
- name: GetApiPublicV1LeadsResponse
  property_count: 2
  slug: hey-sale-get-api-public-v1-leads-response
- name: PatchApiPublicV1IntegrationsSalespeopleIdRequest
  property_count: 3
  slug: hey-sale-patch-api-public-v1-integrations-salespeople-id-request
jsonld:
- class_count: 9
  name: Hey Sale Context
  property_count: 19
  slug: hey-sale-context
layout: provider
mcp_servers:
- description: Remote MCP server at hey.sale.
  name: HeySale MCP Server
  slug: hey-sale-mcp-yml
modified: '2026-11-11'
name: HeySale
nav: Providers
network: true
overview: 'HeySale is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales Automation, Conversational AI, B2B, and Software-as-a-Service.


  The HeySale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HeySale''s developer surface includes documentation, pricing, support, and 17 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: HeySale API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: hey-sale-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.67
      facet: regulatory
      mean: 17.9
      score: 29.0
      weight: 0.15
    base: 28.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 14.0
    discoverability: 66.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hey-sale/hey-sale-2026-12-08T214509.png
security:
- kind: domain-security
  name: HeySale Domain Security
  slug: hey-sale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HeySale Vulnerability Disclosure
  slug: hey-sale-vulnerability-disclosure
  summary_line: no policy recorded
slug: hey-sale
tags:
- Artificial Intelligence
- Sales Automation
- Conversational AI
- B2B
- Software-as-a-Service
website: https://hey.sale/
---
