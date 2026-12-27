---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Private SuperIntelligence Agentic Access
  operation_count: 11
  slug: privatesuperintelligence-si-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://privatesuperintelligence.si/api/v1
  baseurl_source: declared
  description: AI data exposure check.
  name: Private SuperIntelligence Assessment API
  slug: privatesuperintelligence-si-assessment-api
- baseURL: https://privatesuperintelligence.si/api/v1
  baseurl_source: declared
  description: Read-only information about the service.
  name: Private SuperIntelligence Public API
  slug: privatesuperintelligence-si-public-api
- baseURL: https://privatesuperintelligence.si/api/v1
  baseurl_source: declared
  description: Join the waitlist.
  name: Private SuperIntelligence Registration API
  slug: privatesuperintelligence-si-registration-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/privatesuperintelligence-si/agentic-access/privatesuperintelligence-si-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/privatesuperintelligence-si-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/privatesuperintelligence-si/plans/privatesuperintelligence-si-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/privatesuperintelligence-si-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/rules/privatesuperintelligence-si-rules.yml
  title: ''
  type: Spectral
  url: rules/privatesuperintelligence-si-rules.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/json-ld/privatesuperintelligence-si-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/privatesuperintelligence-si-context.jsonld
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/vocabulary/privatesuperintelligence-si-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/privatesuperintelligence-si-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/data-model/privatesuperintelligence-si-data-model.yml
  title: ''
  type: DataModel
  url: data-model/privatesuperintelligence-si-data-model.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/conventions/privatesuperintelligence-si-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/privatesuperintelligence-si-conventions.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/conventions/privatesuperintelligence-si-conventions.yml
  title: ''
  type: Conventions
  url: conventions/privatesuperintelligence-si-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://privatesuperintelligence.si/privacy/
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/errors/privatesuperintelligence-si-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/privatesuperintelligence-si-problem-types.yml
- group: design
  href: https://artifacts.apis.io/privatesuperintelligence-si/conformance/privatesuperintelligence-si-conformance.yml
  title: ''
  type: Conformance
  url: conformance/privatesuperintelligence-si-conformance.yml
- group: agent
  href: https://artifacts.apis.io/privatesuperintelligence-si/llms/privatesuperintelligence-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privatesuperintelligence-si-llms.txt
- group: other
  href: https://artifacts.apis.io/privatesuperintelligence-si/a2a/privatesuperintelligence-si-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/privatesuperintelligence-si-a2a.yml
- group: auth
  href: https://artifacts.apis.io/privatesuperintelligence-si/well-known/privatesuperintelligence-si-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/privatesuperintelligence-si-security.txt
- group: agent
  href: https://artifacts.apis.io/privatesuperintelligence-si/well-known/privatesuperintelligence-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/privatesuperintelligence-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/privatesuperintelligence-si/hosts/privatesuperintelligence-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/privatesuperintelligence-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/privatesuperintelligence-si/vendors/privatesuperintelligence-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/privatesuperintelligence-si-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://privatesuperintelligence.si/blog/
- group: auth
  href: https://artifacts.apis.io/privatesuperintelligence-si/security/privatesuperintelligence-si-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/privatesuperintelligence-si-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/privatesuperintelligence-si/security/privatesuperintelligence-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privatesuperintelligence-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privatesuperintelligence.si/
- group: docs
  title: ''
  type: Documentation
  url: https://privatesuperintelligence.si/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://privatesuperintelligence.si/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privatesuperintelligence.si/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://privatesuperintelligence.si/pricing.md
created: '2026-11-21'
description: Private SuperIntelligence, operated by Mitosis Labs, offers private AI services for founders, owners, and principals. The platform provides uncensored, secure AI that runs exclusively for each client, ensuring data privacy, zero telemetry, and customizable rules. Access is invitation‑only, with a focus on high‑agency decision‑making in finance, legal, and family office contexts. The service emphasizes air‑gapped privacy, expert oversight, and bespoke deployments for confidential enterprise use.
image: https://privatesuperintelligence.si/og/private-superintelligence.jpg
json_schemas:
- name: Benchmarks
  property_count: 2
  slug: privatesuperintelligence-si-benchmarks
- name: Definition
  property_count: 4
  slug: privatesuperintelligence-si-definition
- name: InterestRequest
  property_count: 5
  slug: privatesuperintelligence-si-interest-request
- name: Metric
  property_count: 5
  slug: privatesuperintelligence-si-metric
- name: Passage
  property_count: 6
  slug: privatesuperintelligence-si-passage
- name: PrivacyLayer
  property_count: 4
  slug: privatesuperintelligence-si-privacy-layer
jsonld:
- class_count: 10
  name: Privatesuperintelligence Si Context
  property_count: 44
  slug: privatesuperintelligence-si-context
layout: provider
modified: '2026-11-21'
name: Private SuperIntelligence
nav: Providers
network: true
overview: 'Private SuperIntelligence publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Assessment API, Public API, and Registration API. Tagged areas include Company, Artificial Intelligence, Private, Enterprise, and Security.


  The Private SuperIntelligence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Private SuperIntelligence''s developer surface includes engineering blog, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: Private SuperIntelligence Plans Pricing
  plan_count: 1
  slug: privatesuperintelligence-si-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Private SuperIntelligence API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: privatesuperintelligence-si-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.67
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Private SuperIntelligence Domain Security
  slug: privatesuperintelligence-si-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Private SuperIntelligence Vulnerability Disclosure
  slug: privatesuperintelligence-si-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: privatesuperintelligence-si
tags:
- Company
- Artificial Intelligence
- Private
- Enterprise
- Security
website: https://privatesuperintelligence.si/
---
