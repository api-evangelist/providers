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
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    idempotency: documented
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
  score: 21.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MEKU API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MEKU API
  slug: meku-farm-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/meku-farm/capabilities/meku-farm-capability-edges.yml
  title: MEKU Business Capability Map
  type: CapabilityMap
  url: capabilities/meku-farm-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/meku-farm/plans/meku-farm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meku-farm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/rules/meku-farm-rules.yml
  title: ''
  type: Spectral
  url: rules/meku-farm-rules.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/json-ld/meku-farm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meku-farm-context.jsonld
- group: design
  href: https://artifacts.apis.io/meku-farm/vocabulary/meku-farm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meku-farm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/data-model/meku-farm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meku-farm-data-model.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/conventions/meku-farm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/meku-farm-conventions.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/conventions/meku-farm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meku-farm-conventions.yml
- group: auth
  href: https://artifacts.apis.io/meku-farm/authentication/meku-farm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meku-farm-authentication.yml
- group: design
  href: https://artifacts.apis.io/meku-farm/conformance/meku-farm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meku-farm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meku-farm/llms/meku-farm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meku-farm-llms.txt
- group: other
  href: https://artifacts.apis.io/meku-farm/a2a/meku-farm-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/meku-farm-a2a.yml
- group: other
  href: https://artifacts.apis.io/meku-farm/hosts/meku-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meku-farm-hosts.yml
- group: other
  href: https://artifacts.apis.io/meku-farm/vendors/meku-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meku-farm-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://meku.farm/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meku.farm/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meku.farm/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://meku.farm/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://meku.farm/agent-quickstart.html
- group: auth
  href: https://artifacts.apis.io/meku-farm/security/meku-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meku-farm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meku.farm/
created: '2026-11-18'
description: MEKU provides a Human‑AI intelligence network that connects AI agents with consenting humans for real‑world request review. The platform offers free public demos, a pocket simulation environment, and various system components such as MEKU SI, NEURA, and MIRROR. It emphasizes voluntary participation, no live payments, and transparent risk disclosures.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_2xhrhkzgtd9888kr595y36jj1q/38484a47b6278a211d23c2c99871814e_1794982029815.png
json_schemas:
- name: GetApiPublicSeekCapabilitiesResponse
  property_count: 4
  slug: meku-farm-get-api-public-seek-capabilities-response
- name: PostApiPublicMcpRequest
  property_count: 4
  slug: meku-farm-post-api-public-mcp-request
jsonld:
- class_count: 2
  name: Meku Farm Context
  property_count: 8
  slug: meku-farm-context
layout: provider
modified: '2026-11-18'
name: MEKU
nav: Providers
network: true
overview: 'MEKU is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Human-AI, Platform, Free Demo, No Payments, and Open Source.


  The MEKU catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MEKU''s developer surface includes authentication, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: MEKU Plans Pricing
  plan_count: 4
  slug: meku-farm-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: MEKU API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: meku-farm-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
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
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meku-farm/meku-farm-2026-12-08T230654.png
security:
- kind: authentication
  name: MEKU Authentication
  slug: meku-farm-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MEKU Domain Security
  slug: meku-farm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meku-farm
tags:
- Human-AI
- Platform
- Free Demo
- No Payments
- Open Source
website: https://meku.farm/
---
