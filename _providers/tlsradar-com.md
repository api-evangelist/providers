---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 2
  name: TLS Radar Agentic Access
  operation_count: 42
  slug: tlsradar-com-agentic-access
  summary_line: 42 operations · 22 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: API key management
  name: TLS Radar API Keys API
  slug: tlsradar-com-api-keys-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Check Propagation API from TLS Radar — 1 operation(s) for check propagation.
  name: TLS Radar Check Propagation API
  slug: tlsradar-com-check-propagation-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Create Order API from TLS Radar — 1 operation(s) for create order.
  name: TLS Radar Create Order API
  slug: tlsradar-com-create-order-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: 'Convenience: certificates expiring within a window'
  name: TLS Radar Expiring API
  slug: tlsradar-com-expiring-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Finalize Order API from TLS Radar — 1 operation(s) for finalize order.
  name: TLS Radar Finalize Order API
  slug: tlsradar-com-finalize-order-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Free SSL/TLS scanner - no authentication required
  name: TLS Radar Free Scanner API
  slug: tlsradar-com-free-scanner-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Get Order Status API from TLS Radar — 1 operation(s) for get order status.
  name: TLS Radar Get Order Status API
  slug: tlsradar-com-get-order-status-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Individual domain/host operations
  name: TLS Radar Hosts API
  slug: tlsradar-com-hosts-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Issue Certificate API from TLS Radar — 1 operation(s) for issue certificate.
  name: TLS Radar Issue Certificate API
  slug: tlsradar-com-issue-certificate-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Issue With Csr API from TLS Radar — 1 operation(s) for issue with csr.
  name: TLS Radar Issue With Csr API
  slug: tlsradar-com-issue-with-csr-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The List Order Events API from TLS Radar — 1 operation(s) for list order events.
  name: TLS Radar List Order Events API
  slug: tlsradar-com-list-order-events-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Model Context Protocol (JSON-RPC 2.0) transport for AI agents
  name: TLS Radar MCP API
  slug: tlsradar-com-mcp-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Publicly accessible endpoints (no authentication required)
  name: TLS Radar Public API
  slug: tlsradar-com-public-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Renew Order API from TLS Radar — 1 operation(s) for renew order.
  name: TLS Radar Renew Order API
  slug: tlsradar-com-renew-order-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Domain monitoring group operations
  name: TLS Radar Scan Groups API
  slug: tlsradar-com-scan-groups-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Scan operations and results
  name: TLS Radar Scans API
  slug: tlsradar-com-scans-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Team management operations
  name: TLS Radar Teams API
  slug: tlsradar-com-teams-api
- baseURL: https://tlsradar.com/api/v1
  baseurl_source: declared
  description: Current user information
  name: TLS Radar User API
  slug: tlsradar-com-user-api
- baseURL: https://beacon.tlsradar.com/api
  baseurl_source: declared
  description: The Validate Order API from TLS Radar — 1 operation(s) for validate order.
  name: TLS Radar Validate Order API
  slug: tlsradar-com-validate-order-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/tlsradar-com/capabilities/tlsradar-com-capability-edges.yml
  title: TLS Radar Business Capability Map
  type: CapabilityMap
  url: capabilities/tlsradar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tlsradar-com/agentic-access/tlsradar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tlsradar-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tlsradar-com/plans/tlsradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tlsradar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tlsradar-com/rules/tlsradar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tlsradar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tlsradar-com/json-ld/tlsradar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tlsradar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tlsradar-com/vocabulary/tlsradar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tlsradar-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tlsradar-com/data-model/tlsradar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tlsradar-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/security/tlsradar-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tlsradar-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tlsradar-com/errors/tlsradar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tlsradar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tlsradar-com/conformance/tlsradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tlsradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tlsradar-com/llms/tlsradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tlsradar-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/well-known/tlsradar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tlsradar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tlsradar-com/well-known/tlsradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tlsradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tlsradar-com/hosts/tlsradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tlsradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tlsradar-com/vendors/tlsradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tlsradar-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tlsradar.com/help
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/scopes/tlsradar-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tlsradar-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/authentication/tlsradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tlsradar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/security/tlsradar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tlsradar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tlsradar-com/security/tlsradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tlsradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tlsradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tlsradar.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://tlsradar.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://tlsradar.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tlsradar.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tlsradar.com/privacy_policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tlsradar.com/terms_of_service
- group: other
  title: ''
  type: CookiePolicy
  url: https://tlsradar.com/cookie_policy
- group: auth
  title: ''
  type: GDPR
  url: https://tlsradar.com/gdpr
- group: operate
  title: ''
  type: Contact
  url: https://tlsradar.com/contact
- group: company
  title: ''
  type: About
  url: https://tlsradar.com/about
created: '2026-11-26'
description: TLS Radar provides continuous SSL/TLS certificate monitoring, alerting on expirations, trust issues, revocations, and compliance. It offers free scanning, enterprise-grade alerts, and integrates via REST API, webhooks, and AI agents to keep websites secure and compliant.
image: https://tlsradar.com/og-image.png
json_schemas:
- name: FreeScanResult
  property_count: 1
  slug: tlsradar-com-free-scan-result
- name: HostDetail
  property_count: 10
  slug: tlsradar-com-host-detail
- name: Host
  property_count: 9
  slug: tlsradar-com-host
- name: PricingTier
  property_count: 8
  slug: tlsradar-com-pricing-tier
- name: ScanGroupDetail
  property_count: 10
  slug: tlsradar-com-scan-group-detail
- name: User
  property_count: 14
  slug: tlsradar-com-user
jsonld:
- class_count: 11
  name: Tlsradar Com Context
  property_count: 53
  slug: tlsradar-com-context
layout: provider
modified: '2026-11-26'
name: TLS Radar
nav: Providers
network: true
overview: 'TLS Radar publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including API Keys API, Check Propagation API, Create Order API, and 16 more. Tagged areas include Company, SSL, Monitoring, and Security.


  The TLS Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TLS Radar''s developer surface includes support, authentication, documentation, API reference, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: TLS Radar Plans Pricing
  plan_count: 4
  slug: tlsradar-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: TLS Radar API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 4
  slug: tlsradar-com-rules
scopes:
- name: TLS Radar Scopes
  scope_count: 3
  slug: tlsradar-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.22
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 70.5
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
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
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TLS Radar Authentication
  slug: tlsradar-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: TLS Radar Domain Security
  slug: tlsradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TLS Radar Vulnerability Disclosure
  slug: tlsradar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tlsradar-com
tags:
- Company
- SSL
- Monitoring
- Security
website: https://tlsradar.com/
---
