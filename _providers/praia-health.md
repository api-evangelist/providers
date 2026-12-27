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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for Praia Health platform providing patient experience orchestration services.
  name: Praia Health API
  slug: praia-health-api-2
- description: Praia Health API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Praia Health API
  slug: praia-health-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/praia-health/rules/praia-health-rules.yml
  title: ''
  type: Spectral
  url: rules/praia-health-rules.yml
- group: design
  href: https://artifacts.apis.io/praia-health/json-ld/praia-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/praia-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/praia-health/vocabulary/praia-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/praia-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/praia-health/data-model/praia-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/praia-health-data-model.yml
- group: operate
  href: https://artifacts.apis.io/praia-health/changelog/praia-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/praia-health-changelog.yml
- group: auth
  href: https://artifacts.apis.io/praia-health/authentication/praia-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/praia-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/praia-health/conformance/praia-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/praia-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/praia-health/llms/praia-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praia-health-llms.txt
- group: other
  href: https://artifacts.apis.io/praia-health/hosts/praia-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/praia-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/praia-health/vendors/praia-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/praia-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praiahealth.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.praiahealth.com/company/media
- group: docs
  title: ''
  type: Documentation
  url: https://api.praiahealth.com/docs/p13n/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.praiahealth.com/docs/spi/01_guides/01_quick-start-login
- group: auth
  href: https://artifacts.apis.io/praia-health/security/praia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praiahealth.com/
coverage:
  checked: '2026-12-20'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://api.praiahealth.com/docs/p13n/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Praia Health is a patient experience orchestration platform that empowers health systems to deliver consumer‑grade digital experiences. By integrating digital transformation tools, Praia Health helps reduce patient leakage, increase loyalty, and demonstrate measurable ROI for providers. The platform offers a unified patient journey, value calculators, and partnership integrations, aiming to improve outcomes while easing staff workload.
image: https://cdn.prod.website-files.com/69361462370f29b1f5809d18/697f7f7c8c2c03a57c0af178_Open%20Graph.jpg
json_schemas:
- name: DeleteNamespaceNamespaceAttributesResponse
  property_count: 1
  slug: praia-health-delete-namespace-namespace-attributes-response
- name: GetAttributesResponse
  property_count: 2
  slug: praia-health-get-attributes-response
- name: GetLabOrdersResponse
  property_count: 13
  slug: praia-health-get-lab-orders-response
- name: GetLabProvidersResponse
  property_count: 4
  slug: praia-health-get-lab-providers-response
- name: PostNamespaceNamespaceAttributesRequest
  property_count: 1
  slug: praia-health-post-namespace-namespace-attributes-request
- name: PutNamespaceNamespaceAttributesRequest
  property_count: 1
  slug: praia-health-put-namespace-namespace-attributes-request
jsonld:
- class_count: 8
  name: Praia Health Context
  property_count: 21
  slug: praia-health-context
layout: provider
modified: '2026-12-19'
name: Praia Health
nav: Providers
network: true
overview: 'Praia Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Patient Experience, Digital Health, Health System Platform, Artificial Intelligence, and Patient Engagement.


  The Praia Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Praia Health''s developer surface includes changelog, authentication, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Praia Health API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: praia-health-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 26.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Praia Health Authentication
  slug: praia-health-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Praia Health Domain Security
  slug: praia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: praia-health
tags:
- Patient Experience
- Digital Health
- Health System Platform
- Artificial Intelligence
- Patient Engagement
- Portal Integration
website: https://www.praiahealth.com/
---
