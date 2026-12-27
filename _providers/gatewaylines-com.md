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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 36.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to shipments, insurance, customs filings, tariff lookups, vessel schedules, documents, and webhooks.
  name: Gateway Lines API
  slug: gateway-lines-api
- baseURL: https://app.gatewaylines.com
  baseurl_source: declared
  description: 'Gateway Lines API as documented publicly: 37 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: Gateway Lines API
  slug: gatewaylines-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/gatewaylines-com/capabilities/gatewaylines-com-capability-edges.yml
  title: Gateway Lines Business Capability Map
  type: CapabilityMap
  url: capabilities/gatewaylines-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/gatewaylines-com/rules/gatewaylines-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gatewaylines-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gatewaylines-com/vocabulary/gatewaylines-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gatewaylines-com-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gatewaylines.com/security
- group: design
  href: https://artifacts.apis.io/gatewaylines-com/conformance/gatewaylines-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gatewaylines-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gatewaylines-com/llms/gatewaylines-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gatewaylines-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gatewaylines-com/mcp/gatewaylines-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gatewaylines-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-tariff-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-tariff-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-tariff-gatewaylines-cn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-tariff-gatewaylines-cn-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-oceanrates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-oceanrates-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-lcl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-lcl-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-help-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-green-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-green-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-drayrates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-drayrates-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-check-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-check-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-air-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gatewaylines-com-air-security.txt
- group: agent
  href: https://artifacts.apis.io/gatewaylines-com/well-known/gatewaylines-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gatewaylines-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gatewaylines-com/hosts/gatewaylines-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gatewaylines-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gatewaylines-com/vendors/gatewaylines-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gatewaylines-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gatewaylines.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.gatewaylines.com
- group: operate
  title: ''
  type: StatusPage
  url: https://gatewaylines.com/status
- group: auth
  title: ''
  type: Security
  url: https://gatewaylines.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gatewaylines.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gatewaylines.com/releases
- group: docs
  title: ''
  type: Documentation
  url: https://help.gatewaylines.com/
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/security/gatewaylines-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gatewaylines-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/security/gatewaylines-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gatewaylines-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gatewaylines-com/security/gatewaylines-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatewaylines-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gatewaylines.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.gatewaylines.com/portal-login
- group: start
  title: ''
  type: SignUp
  url: https://gatewaylines.com/sign-up
- group: company
  title: ''
  type: Blog
  url: https://gatewaylines.com/news
- group: commercial
  title: ''
  type: Pricing
  url: https://gatewaylines.com/quote
coverage:
  checked: '2026-11-09'
  detail: Documentation is served as HTML without a published OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://api.gatewaylines.com/api-portal/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Gateway Lines is an ocean freight forwarder and NVOCC offering technology‑driven shipping solutions. The company provides container planning, freight quoting, customs coordination, and cargo insurance across global ports. Their platform includes a client portal for tracking shipments, rate comparison tools, and carbon‑insetting initiatives. Gateway Lines serves industries such as retail, automotive, electronics, and food‑beverage, aiming to simplify international logistics and reduce costs for shippers.
image: https://gatewaylines.com/og-gateway-2026-11.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at gatewaylines.com.
  name: Gateway Lines MCP Server
  slug: gatewaylines-com-mcp-yml
modified: '2026-11-09'
name: Gateway Lines
nav: Providers
network: true
overview: 'Gateway Lines is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ocean Freight, Logistics, NVOCC, and Shipping.


  The Gateway Lines catalog on APIs.io includes 1 Spectral governance ruleset.


  Gateway Lines'' developer surface includes support, changelog, documentation, signup flow, engineering blog, pricing, and 31 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Gateway Lines API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: gatewaylines-com-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 36.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/gatewaylines-com/gatewaylines-com-2026-12-08T211437.png
security:
- kind: domain-security
  name: Gateway Lines Domain Security
  slug: gatewaylines-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gateway Lines Vulnerability Disclosure
  slug: gatewaylines-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gateway Lines Trust Center
  slug: gatewaylines-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
slug: gatewaylines-com
tags:
- Company
- Ocean Freight
- Logistics
- NVOCC
- Shipping
website: https://gatewaylines.com/
---
