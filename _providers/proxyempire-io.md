---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: ProxyEmpire Agentic Access
  operation_count: 30
  slug: proxyempire-io-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- baseURL: https://panel.proxyempire.io/api/v2
  baseurl_source: declared
  description: 'Targeting data: countries, regions, cities, ISPs.'
  name: ProxyEmpire Filters API
  slug: proxyempire-io-filters-api
- baseURL: https://panel.proxyempire.io/api/v2
  baseurl_source: declared
  description: 'IPs paid with IP credits: balance, stock per country, orders, IPs, renewals and Auto Renew.'
  name: ProxyEmpire ISP Proxies API
  slug: proxyempire-io-isp-proxies-api
- baseURL: https://panel.proxyempire.io/api/v2
  baseurl_source: declared
  description: Generate proxy lists and rotate sessions.
  name: ProxyEmpire Proxies API
  slug: proxyempire-io-proxies-api
- baseURL: https://panel.proxyempire.io/api/v2
  baseurl_source: declared
  description: Manage sub-users and their bandwidth.
  name: ProxyEmpire Sub Users API
  slug: proxyempire-io-sub-users-api
- baseURL: https://panel.proxyempire.io/api/v2
  baseurl_source: declared
  description: The authenticated account.
  name: ProxyEmpire User API
  slug: proxyempire-io-user-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/proxyempire-io/agentic-access/proxyempire-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxyempire-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/proxyempire-io/rate-limits/proxyempire-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxyempire-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxyempire-io/plans/proxyempire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxyempire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/rules/proxyempire-io-rules.yml
  title: ''
  type: Spectral
  url: rules/proxyempire-io-rules.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/json-ld/proxyempire-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxyempire-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxyempire-io/vocabulary/proxyempire-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxyempire-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/data-model/proxyempire-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxyempire-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/conventions/proxyempire-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proxyempire-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/conventions/proxyempire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proxyempire-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/security/proxyempire-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/proxyempire-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/scopes/proxyempire-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/proxyempire-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/lifecycle/proxyempire-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proxyempire-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/errors/proxyempire-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxyempire-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proxyempire-io/conformance/proxyempire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxyempire-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/proxyempire-io/overlays/proxyempire-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/proxyempire-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/proxyempire-io/llms/proxyempire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxyempire-io-llms.txt
- group: build
  href: https://artifacts.apis.io/proxyempire-io/mcp/proxyempire-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/proxyempire-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/well-known/proxyempire-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxyempire-io-security.txt
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/well-known/proxyempire-io-panel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxyempire-io-panel-security.txt
- group: agent
  href: https://artifacts.apis.io/proxyempire-io/well-known/proxyempire-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxyempire-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxyempire-io/hosts/proxyempire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxyempire-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxyempire-io/integrations/proxyempire-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxyempire-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proxyempire-io/vendors/proxyempire-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxyempire-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/authentication/proxyempire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxyempire-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/security/proxyempire-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxyempire-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxyempire-io/security/proxyempire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyempire-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxyempire.io/
- group: docs
  title: ''
  type: Documentation
  url: https://proxyempire.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://panel.proxyempire.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://proxyempire.io/docs/quick-start/
- group: company
  title: ''
  type: Blog
  url: https://proxyempire.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://proxyempire.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://panel.proxyempire.io/register
- group: operate
  title: ''
  type: Support
  url: https://proxyempire.io/contact-us/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.proxyempire.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxyempire.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxyempire.io/privacy/
- group: agent
  title: ''
  type: MCPServer
  url: https://proxyempire.io/mcp-server/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://proxyempire.io/llms.txt
- group: company
  title: ''
  type: AboutUs
  url: https://proxyempire.io/about-us/
created: '2026-12-25'
description: ProxyEmpire is a proxy provider, selling proxies since 2020, that offers rotating residential, static residential (ISP), rotating mobile, dedicated 4G/5G mobile and datacenter proxies over HTTP, HTTPS and SOCKS5, with targeting by country, region, city, ZIP, ISP/carrier, ASN and OS, plus scraping APIs. Its public REST API, authenticated with a Bearer API token created in the dashboard, checks account and bandwidth balances, generates proxy lists and rotates sticky sessions, lists targeting locations and ISPs, manages sub-users and bandwidth transfers, and reads usage history. ProxyEmpire also publishes a free, read-only MCP server so AI agents such as Claude, ChatGPT and Cursor can check balances, generate proxy lists and diagnose connections.
image: https://proxyempire.io/wp-content/uploads/2026/10/proxyempire-home-share-card.png
json_schemas:
- name: AsnsResponse
  property_count: 3
  slug: proxyempire-io-asns-response
- name: CountriesResponse
  property_count: 3
  slug: proxyempire-io-countries-response
- name: CreateSubUserRequest
  property_count: 8
  slug: proxyempire-io-create-sub-user-request
- name: ProxyListRequest
  property_count: 12
  slug: proxyempire-io-proxy-list-request
- name: RegionsResponse
  property_count: 3
  slug: proxyempire-io-regions-response
- name: ZipsResponse
  property_count: 3
  slug: proxyempire-io-zips-response
jsonld:
- class_count: 59
  name: Proxyempire Io Context
  property_count: 119
  slug: proxyempire-io-context
layout: provider
mcp_servers:
- description: ''
  name: ProxyEmpire MCP Server
  slug: https-proxyempire-io-mcp-server
modified: '2026-12-25'
name: ProxyEmpire
nav: Providers
network: true
overview: 'ProxyEmpire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Filters API, ISP Proxies API, Proxies API, and 2 more. Tagged areas include Company, Proxies, Residential Proxies, Mobile Proxies, and Datacenter Proxies.


  The ProxyEmpire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProxyEmpire''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: ProxyEmpire Plans Pricing
  plan_count: 19
  slug: proxyempire-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: ProxyEmpire Rate Limits
  slug: proxyempire-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ProxyEmpire API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 7
  slug: proxyempire-io-rules
scopes:
- name: ProxyEmpire Scopes
  scope_count: 5
  slug: proxyempire-io-scopes
  summary_line: 5 scopes
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.2
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProxyEmpire Authentication
  slug: proxyempire-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ProxyEmpire Domain Security
  slug: proxyempire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProxyEmpire Vulnerability Disclosure
  slug: proxyempire-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proxyempire-io
tags:
- Company
- Proxies
- Residential Proxies
- Mobile Proxies
- Datacenter Proxies
- Web Scraping
- MCP
website: https://proxyempire.io/
---
