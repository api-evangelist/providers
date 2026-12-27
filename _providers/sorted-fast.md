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
    agent_card: flavored
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Sorted event registration platform
  name: Sorted API
  slug: sorted-api
- description: 'Sorted Technologies Inc. API as documented publicly: 41 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Sorted Technologies Inc. API
  slug: sorted-fast-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/sorted-fast/capabilities/sorted-fast-capability-edges.yml
  title: Sorted Technologies Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/sorted-fast-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sorted-fast/plans/sorted-fast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sorted-fast-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sorted-fast/rules/sorted-fast-rules.yml
  title: ''
  type: Spectral
  url: rules/sorted-fast-rules.yml
- group: design
  href: https://artifacts.apis.io/sorted-fast/json-ld/sorted-fast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sorted-fast-context.jsonld
- group: design
  href: https://artifacts.apis.io/sorted-fast/vocabulary/sorted-fast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sorted-fast-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sorted-fast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sorted-fast/data-model/sorted-fast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sorted-fast-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sorted-fast/authentication/sorted-fast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sorted-fast-authentication.yml
- group: design
  href: https://artifacts.apis.io/sorted-fast/conformance/sorted-fast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sorted-fast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sorted-fast/llms/sorted-fast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sorted-fast-llms.txt
- group: other
  href: https://artifacts.apis.io/sorted-fast/a2a/sorted-fast-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sorted-fast-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sorted-fast/well-known/sorted-fast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sorted-fast-well-known.yml
- group: other
  href: https://artifacts.apis.io/sorted-fast/hosts/sorted-fast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sorted-fast-hosts.yml
- group: other
  href: https://artifacts.apis.io/sorted-fast/vendors/sorted-fast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sorted-fast-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://sorted.fast/users/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sorted.fast/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sorted.fast/docs/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://sorted.fast/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://sorted.fast/docs/mcp-setup
- group: auth
  href: https://artifacts.apis.io/sorted-fast/security/sorted-fast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sorted-fast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sorted.fast/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on the provider's documented API host.
  evidence:
  - status: 404
    url: https://sorted.fast/api/openapi.json
  - status: 404
    url: https://sorted.fast/api/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sorted Technologies Inc. provides a telecom‑grade event registration platform that handles high‑demand ticket sales, class enrollments, and queue management at massive scale. Built on the BEAM runtime, it offers real‑time queuing, dynamic pricing, Stripe‑integrated payments, and hosted embed pages. The service supports both free and paid events, with robust agent‑to‑agent (MCP) APIs for LLM‑driven automation, and comprehensive documentation for developers.
json_schemas:
- name: PatchApiQueuesIdRequest
  property_count: 9
  slug: sorted-fast-patch-api-queues-id-request
- name: PostApiKeysResponse
  property_count: 7
  slug: sorted-fast-post-api-keys-response
- name: PostApiOrganizersRegisterRequest
  property_count: 5
  slug: sorted-fast-post-api-organizers-register-request
- name: PostApiQueuesRequest
  property_count: 10
  slug: sorted-fast-post-api-queues-request
- name: PostApiUploadsPresignResponse
  property_count: 6
  slug: sorted-fast-post-api-uploads-presign-response
- name: PostMcpRequest
  property_count: 4
  slug: sorted-fast-post-mcp-request
jsonld:
- class_count: 54
  name: Sorted Fast Context
  property_count: 50
  slug: sorted-fast-context
layout: provider
modified: '2026-11-25'
name: Sorted Technologies Inc.
nav: Providers
network: true
overview: 'Sorted Technologies Inc. is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event Registration, API Platform, Telecommunications, BEAM, and Dynamic Pricing.


  The Sorted Technologies Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sorted Technologies Inc.''s developer surface includes authentication, signup flow, pricing, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Sorted Technologies Inc. Plans Pricing
  plan_count: 1
  slug: sorted-fast-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Sorted Technologies Inc. API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: sorted-fast-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 20.4
      score: 14.8
      weight: 0.15
    base: 33.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 38.8
    discoverability: 71.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sorted Technologies Inc. Authentication
  slug: sorted-fast-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sorted Technologies Inc. Domain Security
  slug: sorted-fast-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sorted-fast
tags:
- Event Registration
- API Platform
- Telecommunications
- BEAM
- Dynamic Pricing
website: https://sorted.fast/
---
