---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Farmable platform
  name: Farmable API
  slug: farmable-api
- description: 'Farmable API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Farmable API
  slug: farmable-tech-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/farmable-tech/capabilities/farmable-tech-capability-edges.yml
  title: Farmable Business Capability Map
  type: CapabilityMap
  url: capabilities/farmable-tech-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/farmable-tech/rate-limits/farmable-tech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmable-tech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farmable-tech/plans/farmable-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmable-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/farmable-tech/rules/farmable-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/farmable-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/farmable-tech/json-ld/farmable-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/farmable-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/farmable-tech/vocabulary/farmable-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmable-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/farmable-tech/data-model/farmable-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/farmable-tech-data-model.yml
- group: design
  href: https://artifacts.apis.io/farmable-tech/conformance/farmable-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmable-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farmable-tech/llms/farmable-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmable-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/farmable-tech/hosts/farmable-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmable-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmable-tech/vendors/farmable-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmable-tech-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://farmable.tech/help/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://farmable.tech/get-started/talk-to-us
- group: operate
  title: ''
  type: ChangeLog
  url: https://farmable.tech/resources/whats-new
- group: company
  title: ''
  type: Blog
  url: https://farmable.tech/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Farmable
- group: auth
  href: https://artifacts.apis.io/farmable-tech/security/farmable-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmable-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmable.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.farmable.tech/en/
- group: docs
  title: ''
  type: APIReference
  url: https://farmable.tech/resources/api
- group: commercial
  title: ''
  type: Pricing
  url: https://farmable.tech/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmable.tech/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmable.tech/privacy-policy
coverage:
  checked: '2026-11-09'
  detail: Documentation is rendered as JavaScript with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 404
    url: https://api.farmable.tech/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Farmable provides an AI‑assisted farm operations platform for growers, offering record‑keeping, pest‑management, spray compliance, fertilization planning, harvest tracking, labour management and integrated APIs. The solution is GlobalGAP, FSMA and EU‑digital‑record compliant, serving over 2,100 farms across 18 countries.
image: https://farmable.tech/img/orchard-rows-fjord-share.jpg
json_schemas:
- name: GetV1SprayRecordsResponse
  property_count: 13
  slug: farmable-tech-get-v1-spray-records-response
jsonld:
- class_count: 1
  name: Farmable Tech Context
  property_count: 13
  slug: farmable-tech-context
layout: provider
modified: '2026-11-09'
name: Farmable
nav: Providers
network: true
overview: 'Farmable is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Farm Management, Software-as-a-Service, and Artificial Intelligence.


  The Farmable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Farmable''s developer surface includes support, getting-started guide, changelog, engineering blog, documentation, API reference, pricing, and 16 more developer resources.'
plans:
- name: Farmable Plans Pricing
  plan_count: 5
  slug: farmable-tech-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Farmable Rate Limits
  slug: farmable-tech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Farmable API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: farmable-tech-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.2
    catalog_earned_first_party: 20.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 20.7
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Farmable Domain Security
  slug: farmable-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: farmable-tech
tags:
- Agriculture
- Farm Management
- Software-as-a-Service
- Artificial Intelligence
website: https://farmable.tech/
---
