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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SeoPerseo platform providing SEO insights and automation.
  name: SeoPerseo API
  slug: seoperseo-api
- description: 'SeoPerseo API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: SeoPerseo API
  slug: seoperseo-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/seoperseo-com/capabilities/seoperseo-com-capability-edges.yml
  title: SeoPerseo Business Capability Map
  type: CapabilityMap
  url: capabilities/seoperseo-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/seoperseo-com/plans/seoperseo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoperseo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seoperseo-com/rules/seoperseo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seoperseo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seoperseo-com/json-ld/seoperseo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seoperseo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/seoperseo-com/vocabulary/seoperseo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seoperseo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seoperseo-com/data-model/seoperseo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seoperseo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/seoperseo-com/conformance/seoperseo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seoperseo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seoperseo-com/llms/seoperseo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoperseo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/seoperseo-com/well-known/seoperseo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoperseo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoperseo-com/hosts/seoperseo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoperseo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoperseo-com/vendors/seoperseo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoperseo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://seoperseo.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://seoperseo.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/seoperseo-com/security/seoperseo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoperseo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoperseo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seoperseo.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://seoperseo.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoperseo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoperseo.com/terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://seoperseo.com/developers
coverage:
  checked: '2026-11-24'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications are available.
  evidence:
  - status: 200
    url: https://seoperseo.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SeoPerseo is an AI‑powered SEO inbox platform that consolidates audits, keyword research, competitor analysis and technical SEO data into actionable messages. Users interact via a chat‑style interface, leveraging large language models like Claude and ChatGPT to interpret data, prioritize opportunities, and guide next steps. The service targets marketers, agencies and freelancers seeking a decision‑focused workflow rather than raw dashboards.
image: https://seoperseo.com/og-image.jpg
json_schemas:
- name: PostApiPublicV1OperationsOpportunitiesListRequest
  property_count: 1
  slug: seoperseo-com-post-api-public-v1-operations-opportunities-list-request
- name: PostApiPublicV1OperationsPageAuditRunRequest
  property_count: 2
  slug: seoperseo-com-post-api-public-v1-operations-page-audit-run-request
- name: PostApiPublicV1OperationsRequest
  property_count: 1
  slug: seoperseo-com-post-api-public-v1-operations-request
jsonld:
- class_count: 3
  name: Seoperseo Com Context
  property_count: 2
  slug: seoperseo-com-context
layout: provider
modified: '2026-11-24'
name: SeoPerseo
nav: Providers
network: true
overview: 'SeoPerseo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  The SeoPerseo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeoPerseo''s developer surface includes getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: SeoPerseo Plans Pricing
  plan_count: 3
  slug: seoperseo-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SeoPerseo API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: seoperseo-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.41
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 22.4
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SeoPerseo Domain Security
  slug: seoperseo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: seoperseo-com
tags:
- SEO
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
website: https://seoperseo.com/
---
