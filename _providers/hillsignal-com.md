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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public records intelligence API providing access to bills, executive orders, contracts, lobbying, PAC money and trades.
  name: HillSignal API
  slug: hillsignal-api
- description: 'HillSignal API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HillSignal API
  slug: hillsignal-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/hillsignal-com/capabilities/hillsignal-com-capability-edges.yml
  title: HillSignal Business Capability Map
  type: CapabilityMap
  url: capabilities/hillsignal-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/hillsignal-com/rules/hillsignal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hillsignal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hillsignal-com/json-ld/hillsignal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hillsignal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hillsignal-com/vocabulary/hillsignal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hillsignal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hillsignal-com/data-model/hillsignal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hillsignal-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/hillsignal-com/conformance/hillsignal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hillsignal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hillsignal-com/llms/hillsignal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hillsignal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hillsignal-com/hosts/hillsignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hillsignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hillsignal-com/vendors/hillsignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hillsignal-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hillsignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hillsignal.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hillsignal.com/press
- group: start
  title: ''
  type: Login
  url: https://www.hillsignal.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hillsignal.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.hillsignal.com/blog
- group: auth
  href: https://artifacts.apis.io/hillsignal-com/security/hillsignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hillsignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hillsignal.com/
coverage:
  checked: '2026-11-11'
  detail: The provider offers a developer portal but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts are publicly available.
  evidence:
  - status: 200
    url: https://www.hillsignal.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: HillSignal provides public-records intelligence by aggregating bills, executive orders, contracts, lobbying, foreign agents, PAC money and trades to show what the U.S. government is doing and who is positioned. The platform offers a free plan with real‑time signal feed and AI assistant, and paid tiers for full history, alerts, and a Pro terminal.
image: https://www.hillsignal.com/og-image.png
json_schemas:
- name: GetApiMcpResponse
  property_count: 4
  slug: hillsignal-com-get-api-mcp-response
- name: GetApiV1Response
  property_count: 1
  slug: hillsignal-com-get-api-v1-response
jsonld:
- class_count: 2
  name: Hillsignal Com Context
  property_count: 5
  slug: hillsignal-com-context
layout: provider
modified: '2026-11-11'
name: HillSignal
nav: Providers
network: true
overview: 'HillSignal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Hill Signal, Data Intelligence, Government, and Finance.


  The HillSignal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HillSignal''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: HillSignal API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: hillsignal-com-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 22.4
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 23.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hillsignal-com/hillsignal-com-2026-12-08T214656.png
security:
- kind: domain-security
  name: HillSignal Domain Security
  slug: hillsignal-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hillsignal-com
tags:
- Hill Signal
- Data Intelligence
- Government
- Finance
website: https://hillsignal.com/
---
