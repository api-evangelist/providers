---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Production Engine exposes a REST API at /api/v1 for workspace data, tokens, and MCP JSON-RPC server.
  name: Production Engine API
  slug: production-engine-api
- description: 'Production Engine API as documented publicly: 64 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Production Engine API
  slug: production-engine-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/production-engine-com/plans/production-engine-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/production-engine-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/production-engine-com/rules/production-engine-com-rules.yml
  title: ''
  type: Spectral
  url: rules/production-engine-com-rules.yml
- group: design
  href: https://artifacts.apis.io/production-engine-com/json-ld/production-engine-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/production-engine-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/production-engine-com/vocabulary/production-engine-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/production-engine-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/production-engine-com/data-model/production-engine-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/production-engine-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/production-engine-com/conventions/production-engine-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/production-engine-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/production-engine-com/conventions/production-engine-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/production-engine-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://production-engine.com/security
- group: design
  href: https://artifacts.apis.io/production-engine-com/conformance/production-engine-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/production-engine-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/production-engine-com/llms/production-engine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/production-engine-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/production-engine-com/well-known/production-engine-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/production-engine-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/production-engine-com/hosts/production-engine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/production-engine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/production-engine-com/vendors/production-engine-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/production-engine-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://production-engine.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://production-engine.com/status
- group: auth
  title: ''
  type: Security
  url: https://production-engine.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://production-engine.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://production-engine.com/pricing
- group: start
  title: ''
  type: Login
  url: https://production-engine.com/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://production-engine.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://production-engine.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://production-engine.com/developers/quickstart
- group: auth
  href: https://artifacts.apis.io/production-engine-com/security/production-engine-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/production-engine-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/production-engine-com/security/production-engine-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/production-engine-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/production-engine-com/security/production-engine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/production-engine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://production-engine.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://production-engine.com/api/mcp
  - status: 200
    url: https://production-engine.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: Production Engine provides end-to-end production management software for commercial film and photo companies. It helps estimate rates, run shoots, track hot costs, and manage billing to close jobs efficiently. The platform offers features for budgeting, scheduling, cost tracking, and comprehensive job closure, aiming to streamline the entire production workflow from brief to final invoice.
image: https://production-engine.com/opengraph-image.png?opengraph-image.0bplrrwsuvbmo.png
json_schemas:
- name: GetDeliverablesIdResponse
  property_count: 17
  slug: production-engine-com-get-deliverables-id-response
- name: GetDeliverablesIdVersionsResponse
  property_count: 12
  slug: production-engine-com-get-deliverables-id-versions-response
- name: GetVersionsIdNotesResponse
  property_count: 11
  slug: production-engine-com-get-versions-id-notes-response
- name: PatchDeliverablesIdResponse
  property_count: 15
  slug: production-engine-com-patch-deliverables-id-response
- name: PostDeliverablesIdVersionsResponse
  property_count: 12
  slug: production-engine-com-post-deliverables-id-versions-response
- name: PostProjectsIdDeliverablesResponse
  property_count: 15
  slug: production-engine-com-post-projects-id-deliverables-response
jsonld:
- class_count: 68
  name: Production Engine Com Context
  property_count: 95
  slug: production-engine-com-context
layout: provider
modified: '2026-11-21'
name: Production Engine
nav: Providers
network: true
overview: 'Production Engine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Production, Film, Photography, Software, and Management.


  The Production Engine catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Production Engine''s developer surface includes pricing, changelog, getting-started guide, and 23 more developer resources.'
plans:
- name: Production Engine Plans Pricing
  plan_count: 3
  slug: production-engine-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Production Engine API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 2
  slug: production-engine-com-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 39.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 25.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Production Engine Domain Security
  slug: production-engine-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Production Engine Vulnerability Disclosure
  slug: production-engine-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Production Engine Trust Center
  slug: production-engine-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: production-engine-com
tags:
- Production
- Film
- Photography
- Software
- Management
website: https://production-engine.com/
---
