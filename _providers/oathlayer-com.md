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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Oathlayer verification and trust services
  name: Oathlayer API
  slug: oathlayer-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/oathlayer-com/conformance/oathlayer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oathlayer-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/oathlayer-com/hosts/oathlayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oathlayer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oathlayer-com/vendors/oathlayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oathlayer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oathlayer.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oathlayer.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://oathlayer.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://oathlayer.com/docs
- group: auth
  href: https://artifacts.apis.io/oathlayer-com/security/oathlayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oathlayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oathlayer.com/
coverage:
  checked: '2026-11-20'
  detail: API documentation page renders via JavaScript, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://oathlayer.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Oathlayer provides a trust layer for AI, offering verification, documentation, and auditability of AI-generated answers. The platform checks case citations against official court sources and ensures every response is trustworthy and compliant.
json_schemas:
- name: PostApiVerifyRequest
  property_count: 1
  slug: oathlayer-com-post-api-verify-request
jsonld:
- class_count: 1
  name: Oathlayer Com Context
  property_count: 1
  slug: oathlayer-com-context
layout: provider
modified: '2026-11-20'
name: Oathlayer
nav: Providers
network: true
overview: 'Oathlayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trust, Verification, Documentation, and Compliance.


  The Oathlayer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oathlayer''s developer surface includes documentation and 8 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Oathlayer API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: oathlayer-com-rules
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 7.9
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 18.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oathlayer Domain Security
  slug: oathlayer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oathlayer-com
tags:
- Artificial Intelligence
- Trust
- Verification
- Documentation
- Compliance
website: https://oathlayer.com/
---
