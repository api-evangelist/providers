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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 16.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API v1 for managing monitors, checks, and alerts. Requires Bearer token.
  name: SiteGuardian API
  slug: siteguardian-api
- description: 'SiteGuardian API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SiteGuardian API
  slug: siteguardian-io-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/siteguardian-io/capabilities/siteguardian-io-capability-edges.yml
  title: SiteGuardian Business Capability Map
  type: CapabilityMap
  url: capabilities/siteguardian-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/siteguardian-io/plans/siteguardian-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siteguardian-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/siteguardian-io/rules/siteguardian-io-rules.yml
  title: ''
  type: Spectral
  url: rules/siteguardian-io-rules.yml
- group: design
  href: https://artifacts.apis.io/siteguardian-io/json-ld/siteguardian-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/siteguardian-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/siteguardian-io/vocabulary/siteguardian-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/siteguardian-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/siteguardian-io/data-model/siteguardian-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/siteguardian-io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://siteguardian.io/help#security
- group: design
  href: https://artifacts.apis.io/siteguardian-io/conformance/siteguardian-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/siteguardian-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/siteguardian-io/llms/siteguardian-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siteguardian-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/siteguardian-io/well-known/siteguardian-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/siteguardian-io-security.txt
- group: agent
  href: https://artifacts.apis.io/siteguardian-io/well-known/siteguardian-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siteguardian-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/siteguardian-io/hosts/siteguardian-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siteguardian-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://siteguardian.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siteguardian.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://siteguardian.io/billing/plans
- group: start
  title: ''
  type: Login
  url: https://siteguardian.io/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://siteguardian.io/docs
- group: company
  title: ''
  type: Blog
  url: https://siteguardian.io/blog
- group: auth
  href: https://artifacts.apis.io/siteguardian-io/security/siteguardian-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/siteguardian-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/siteguardian-io/security/siteguardian-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siteguardian-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siteguardian.io/
coverage:
  checked: '2026-11-25'
  detail: API requires Bearer token authentication, no public spec available.
  evidence:
  - status: 200
    url: https://siteguardian.io/docs/api
  reason: auth-required
  state: gated
created: '2026-11-25'
description: SiteGuardian provides a SaaS platform that continuously monitors website security, compliance, and operational risk. It offers free instant scans without an account and paid plans for ongoing monitoring, policy management, and evidence generation for audits. Features include SSL and DNS checks, security headers, email authentication, GDPR, NIS2, CRA, and EAA compliance mapping, as well as ISO 27001 ISMS integration. The service is EU‑hosted in Germany, emphasizes data residency, and supplies downloadable evidence packs for auditors.
image: https://siteguardian.io/static/og-image.png
json_schemas:
- name: GetApiV1ApiKeysResponse
  property_count: 1
  slug: siteguardian-io-get-api-v1-api-keys-response
- name: GetApiV1MonitorsResponse
  property_count: 2
  slug: siteguardian-io-get-api-v1-monitors-response
- name: PostApiV1ApiKeysResponse
  property_count: 1
  slug: siteguardian-io-post-api-v1-api-keys-response
- name: PostApiV1MonitorsRequest
  property_count: 3
  slug: siteguardian-io-post-api-v1-monitors-request
jsonld:
- class_count: 4
  name: Siteguardian Io Context
  property_count: 6
  slug: siteguardian-io-context
layout: provider
modified: '2026-11-25'
name: SiteGuardian
nav: Providers
network: true
overview: 'SiteGuardian is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Website Security, Compliance Monitoring, EU Regulations, SSL Monitoring, and Accessibility Audit.


  The SiteGuardian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SiteGuardian''s developer surface includes pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: SiteGuardian Plans Pricing
  plan_count: 4
  slug: siteguardian-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SiteGuardian API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: siteguardian-io-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 31.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SiteGuardian Domain Security
  slug: siteguardian-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SiteGuardian Vulnerability Disclosure
  slug: siteguardian-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: siteguardian-io
tags:
- Website Security
- Compliance Monitoring
- EU Regulations
- SSL Monitoring
- Accessibility Audit
- Risk Monitoring
website: https://siteguardian.io/
---
