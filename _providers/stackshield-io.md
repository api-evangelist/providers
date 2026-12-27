---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'StackShield REST API v1 provides endpoints for managing checks, scans, and security tests. All endpoints require an Authorization: Bearer token.'
  name: StackShield REST API
  slug: stackshield-rest-api
- description: 'StackShield API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: StackShield API
  slug: stackshield-io-api
artifact_total: 15
asyncapis:
- description: ''
  name: Stackshield Io Webhooks
  slug: stackshield-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/stackshield-io/capabilities/stackshield-io-capability-edges.yml
  title: StackShield Business Capability Map
  type: CapabilityMap
  url: capabilities/stackshield-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/stackshield-io/rate-limits/stackshield-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackshield-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackshield-io/plans/stackshield-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackshield-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stackshield-io/rules/stackshield-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stackshield-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stackshield-io/json-ld/stackshield-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stackshield-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stackshield-io/vocabulary/stackshield-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackshield-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stackshield-io/asyncapi/stackshield-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stackshield-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stackshield-io/data-model/stackshield-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stackshield-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://stackshield.io/compliance
- group: design
  href: https://artifacts.apis.io/stackshield-io/conformance/stackshield-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackshield-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackshield-io/llms/stackshield-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackshield-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackshield-io/well-known/stackshield-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackshield-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackshield-io/hosts/stackshield-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackshield-io-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://stackshield.io/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://stackshield.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://stackshield.io/oss/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://stackshield.io/docs/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://stackshield.io/docs/guide/getting-started
- group: auth
  href: https://artifacts.apis.io/stackshield-io/security/stackshield-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stackshield-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stackshield-io/security/stackshield-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackshield-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackshield.io/
- group: docs
  title: ''
  type: Documentation
  url: https://stackshield.io/docs
- group: company
  title: ''
  type: Blog
  url: https://stackshield.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://stackshield.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackshield.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackshield.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://stackshield.io/contact
coverage:
  checked: '2026-11-25'
  detail: API documentation requires authentication and provides no public OpenAPI spec.
  evidence:
  - status: 200
    url: https://stackshield.io/docs/api
  reason: partner-login
  state: gated
created: '2026-11-25'
description: StackShield provides continuous security monitoring for Laravel applications, detecting vulnerabilities, misconfigurations, and exposed debug tools. Founded in 2025, the platform offers free scanning tools, paid monitoring, and integrates with development workflows to keep applications secure from external attacks.
image: https://stackshield.io/og/title.png?eyebrow=StackShield&subtitle=Attackers%20scan%20your%20Laravel%20app%20the%20moment%20you%20deploy.%20StackShield%20runs%2030%2B%20external%20security%20checks%20on%20every%20deploy%20and%20alerts%20you%20before%20they%20find%20a%20gap.&title=Laravel%20Security%20Monitoring%20%26%20Scanner&signature=c51f431a1f0bf8a6c248412f545b2017890e0a9879b3e008c077ba5932a78ed0
json_schemas:
- name: GetApiV1ChecksCheckidResponse
  property_count: 2
  slug: stackshield-io-get-api-v1-checks-checkid-response
- name: GetApiV1IssuesIssueidResponse
  property_count: 3
  slug: stackshield-io-get-api-v1-issues-issueid-response
- name: GetApiV1ScansResponse
  property_count: 3
  slug: stackshield-io-get-api-v1-scans-response
- name: GetApiV1StatsResponse
  property_count: 3
  slug: stackshield-io-get-api-v1-stats-response
- name: PostApiV1ChecksRequest
  property_count: 5
  slug: stackshield-io-post-api-v1-checks-request
- name: PostApiV1ChecksResponse
  property_count: 3
  slug: stackshield-io-post-api-v1-checks-response
jsonld:
- class_count: 9
  name: Stackshield Io Context
  property_count: 15
  slug: stackshield-io-context
layout: provider
modified: '2026-11-25'
name: StackShield
nav: Providers
network: true
overview: 'StackShield is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Laravel, Monitoring, and Software-as-a-Service.


  The StackShield catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  StackShield''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: StackShield Plans Pricing
  plan_count: 4
  slug: stackshield-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: StackShield Rate Limits
  slug: stackshield-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: StackShield API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: stackshield-io-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 45.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 32.9
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StackShield Domain Security
  slug: stackshield-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: StackShield Trust Center
  slug: stackshield-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: stackshield-io
tags:
- Security
- Laravel
- Monitoring
- Software-as-a-Service
website: https://stackshield.io/
---
