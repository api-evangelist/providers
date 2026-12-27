---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PatchMon Agentic Access
  operation_count: 1
  slug: patchmon-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.patchmon.net/api/v1
  baseurl_source: declared
  description: Endpoints using scoped credentials (Basic Auth, integration_type api)
  name: PatchMon Scoped API - Hosts API
  phrasing_intents:
  - id: getApiHosts
    intent: List hosts with IP and groups
    question: Which hosts are missing security updates?
  phrasing_ops: 1
  slug: patchmon-scoped-api-hosts-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/patchmon/agentic-access/patchmon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patchmon-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/patchmon/rate-limits/patchmon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patchmon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patchmon/plans/patchmon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patchmon-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patchmon/rules/patchmon-rules.yml
  title: ''
  type: Spectral
  url: rules/patchmon-rules.yml
- group: design
  href: https://artifacts.apis.io/patchmon/vocabulary/patchmon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/patchmon-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.patchmon.net/
- group: auth
  href: https://artifacts.apis.io/patchmon/authentication/patchmon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patchmon-authentication.yml
- group: design
  href: https://artifacts.apis.io/patchmon/errors/patchmon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patchmon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patchmon/conformance/patchmon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patchmon-conformance.yml
- group: other
  href: https://artifacts.apis.io/patchmon/overlays/patchmon-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/patchmon-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/patchmon/well-known/patchmon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patchmon-security.txt
- group: agent
  href: https://artifacts.apis.io/patchmon/well-known/patchmon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patchmon-well-known.yml
- group: other
  href: https://artifacts.apis.io/patchmon/hosts/patchmon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patchmon-hosts.yml
- group: other
  href: https://artifacts.apis.io/patchmon/vendors/patchmon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patchmon-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://patchmon.net/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://patchmon.net/security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.patchmon.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://patchmon.net/docs/patchmon-operator-guide/first-time-admin-setup
- group: auth
  href: https://artifacts.apis.io/patchmon/security/patchmon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/patchmon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/patchmon/security/patchmon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patchmon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patchmon/security/patchmon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patchmon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patchmon.net/
- group: docs
  title: ''
  type: Documentation
  url: https://patchmon.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://patchmon.net/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://patchmon.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/patchmon
- group: commercial
  title: ''
  type: Pricing
  url: https://patchmon.net/pricing
- group: start
  title: ''
  type: Login
  url: https://patchmon.net/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patchmon.net/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patchmon.net/legal/privacy-policy
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.patchmon.net/roadmap
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/patchmon
- group: commercial
  href: https://artifacts.apis.io/patchmon/terms/patchmon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/patchmon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/patchmon/privacy/patchmon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/patchmon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/patchmon/compliance/patchmon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/patchmon-compliance.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://feedback.patchmon.net/api/mcp
  - status: 401
    url: https://portal.patchmon.net/mcp
  - status: 200
    url: https://patchmon.net/
  reason: partner-login
  state: gated
created: '2026-10-28'
description: PatchMon provides a patch management platform for Linux, FreeBSD, and Windows servers. It offers a web dashboard, REST API, and integrations to automate update deployment, compliance reporting, and audit trails. Available as a cloud service or self‑hosted open‑source edition under AGPL‑v3.
finops:
- has_sources: true
  method: derived
  name: PatchMon Finops
  primary_unit: ''
  service_category: ''
  slug: patchmon-finops
  template: true
image: https://patchmon.net/assets/logo_square_default.svg
layout: provider
modified: '2026-10-28'
name: PatchMon
nav: Providers
network: true
overview: 'PatchMon publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Scoped API - Hosts API. Tagged areas include Company, Patch Management, Linux, FreeBSD, and Windows.


  The PatchMon catalog on APIs.io includes 1 Spectral governance ruleset.


  PatchMon''s developer surface includes authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: PatchMon Plans Pricing
  plan_count: 3
  slug: patchmon-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: PatchMon Rate Limits
  slug: patchmon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: PatchMon API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: patchmon-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 55.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 62.8
    catalog_earned_first_party: 20.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 22.0
    contract_quality: 46.5
    developer_ergonomics: 53.5
    discoverability: 76.8
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/patchmon/patchmon-2026-11-03T140957.png
security:
- kind: authentication
  name: PatchMon Authentication
  slug: patchmon-authentication
  summary_line: 6 schemes
- kind: domain-security
  name: PatchMon Domain Security
  slug: patchmon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PatchMon Vulnerability Disclosure
  slug: patchmon-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PatchMon Trust Center
  slug: patchmon-trust-center
  summary_line: ISO 27001
slug: patchmon
tags:
- Company
- Patch Management
- Linux
- FreeBSD
- Windows
- Open Source
website: https://patchmon.net/
---
