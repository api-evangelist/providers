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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: false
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Marrow provides health data aggregation and AI logging via its mobile app. Documentation is at the Guides page.
  name: Marrow API
  slug: marrow-api
- baseURL: https://connect.marrowhealthapp.com
  baseurl_source: declared
  description: 'Marrow API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Marrow API
  slug: marrowhealthapp-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/marrowhealthapp-com/capabilities/marrowhealthapp-com-capability-edges.yml
  title: Marrow Business Capability Map
  type: CapabilityMap
  url: capabilities/marrowhealthapp-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/marrowhealthapp-com/rules/marrowhealthapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/marrowhealthapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/marrowhealthapp-com/json-ld/marrowhealthapp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marrowhealthapp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/marrowhealthapp-com/vocabulary/marrowhealthapp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marrowhealthapp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marrowhealthapp-com/data-model/marrowhealthapp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marrowhealthapp-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://marrowhealthapp.com/privacy
- group: design
  href: https://artifacts.apis.io/marrowhealthapp-com/conformance/marrowhealthapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marrowhealthapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marrowhealthapp-com/llms/marrowhealthapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marrowhealthapp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/marrowhealthapp-com/well-known/marrowhealthapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marrowhealthapp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/marrowhealthapp-com/well-known/marrowhealthapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marrowhealthapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/marrowhealthapp-com/hosts/marrowhealthapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marrowhealthapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/marrowhealthapp-com/vendors/marrowhealthapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marrowhealthapp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marrowhealthapp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://marrowhealthapp.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marrowhealthapp.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://marrowhealthapp.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarrowHealth
- group: docs
  title: ''
  type: Documentation
  url: https://marrowhealthapp.com/guides
- group: auth
  href: https://artifacts.apis.io/marrowhealthapp-com/security/marrowhealthapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marrowhealthapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marrowhealthapp-com/security/marrowhealthapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marrowhealthapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marrowhealthapp.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/marrowhealth/marrow-mcp
coverage:
  checked: '2026-11-18'
  detail: Guides page provides documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://marrowhealthapp.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Marrow Health is a free health and fitness app for iPhone and Apple Watch that aggregates data from Apple Health, wearables, and various apps. It offers logging of food, workouts, and health metrics, and integrates AI assistants like ChatGPT and Claude to simplify entry. Users can sync data across devices, view charts and histories, and benefit from AI‑driven insights. The app emphasizes privacy, affordability, and a clean, intuitive interface, aiming to centralize personal health information in one place.
image: https://marrowhealthapp.com/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 3
  slug: marrowhealthapp-com-post-mcp-request
- name: PostMcpResponse
  property_count: 3
  slug: marrowhealthapp-com-post-mcp-response
- name: PostRequest
  property_count: 3
  slug: marrowhealthapp-com-post-request
jsonld:
- class_count: 3
  name: Marrowhealthapp Com Context
  property_count: 5
  slug: marrowhealthapp-com-context
layout: provider
modified: '2026-11-17'
name: Marrow
nav: Providers
network: true
overview: 'Marrow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fitness, Apple Health, Artificial Intelligence, and Mobile.


  The Marrow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marrow''s developer surface includes support, documentation, and 20 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Marrow API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: marrowhealthapp-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 27.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 20.2
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marrowhealthapp-com/marrowhealthapp-com-2026-12-08T230236.png
security:
- kind: domain-security
  name: Marrow Domain Security
  slug: marrowhealthapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marrow Vulnerability Disclosure
  slug: marrowhealthapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: marrowhealthapp-com
tags:
- Health
- Fitness
- Apple Health
- Artificial Intelligence
- Mobile
website: https://marrowhealthapp.com/
---
