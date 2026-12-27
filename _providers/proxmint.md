---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Proxmint Agentic Access
  operation_count: 7
  slug: proxmint-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://proxmint.com
  baseurl_source: declared
  description: Proxmint customer API for reading account balance and product status, usage, pricing, and generating HTTP or SOCKS5 proxy lines, authenticated with a read-only API key.
  name: Proxmint Customer API
  slug: proxmint-customer-api-api
- baseURL: https://proxmint.com
  baseurl_source: declared
  description: Proxmint free proxies endpoint returning the public free proxy list.
  name: Proxmint Free proxies API
  slug: proxmint-free-proxies-api
- baseURL: https://proxmint.com
  baseurl_source: declared
  description: Proxmint geolocation endpoint returning IP geolocation details.
  name: Proxmint Geolocation API
  slug: proxmint-geolocation-api
- description: Hosted remote MCP server (Streamable HTTP) letting AI assistants read pricing without sign-in and, with a Bearer API key or sign-in, read account and usage, generate proxy lines, check connections and
  name: Proxmint MCP Server
  slug: proxmint-mcp-server
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/proxmint/capabilities/proxmint-capability-edges.yml
  title: Proxmint Business Capability Map
  type: CapabilityMap
  url: capabilities/proxmint-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/proxmint/integrations/proxmint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/proxmint-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/proxmint/agentic-access/proxmint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxmint-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/proxmint/rules/proxmint-rules.yml
  title: ''
  type: Spectral
  url: rules/proxmint-rules.yml
- group: design
  href: https://artifacts.apis.io/proxmint/json-ld/proxmint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxmint-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxmint/vocabulary/proxmint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxmint-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/proxmint/data-model/proxmint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxmint-data-model.yml
- group: design
  href: https://artifacts.apis.io/proxmint/errors/proxmint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxmint-problem-types.yml
- group: commercial
  href: https://artifacts.apis.io/proxmint/plans/proxmint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxmint-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/proxmint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/proxmint/security/proxmint-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/proxmint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxmint/authentication/proxmint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxmint-authentication.yml
- group: design
  href: https://artifacts.apis.io/proxmint/conformance/proxmint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxmint-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxmint/llms/proxmint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxmint-llms.txt
- group: build
  href: https://artifacts.apis.io/proxmint/mcp/proxmint-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/proxmint-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/proxmint/mcp/proxmint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxmint-mcp.yml
- group: auth
  href: https://artifacts.apis.io/proxmint/well-known/proxmint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxmint-security.txt
- group: agent
  href: https://artifacts.apis.io/proxmint/well-known/proxmint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxmint-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxmint/hosts/proxmint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxmint-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxmint/vendors/proxmint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxmint-vendors.yml
- group: build
  href: https://artifacts.apis.io/proxmint/packages/proxmint-packages.yml
  title: ''
  type: SDKs
  url: packages/proxmint-packages.yml
- group: build
  href: https://artifacts.apis.io/proxmint/packages/proxmint-packages.yml
  title: ''
  type: Packages
  url: packages/proxmint-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://proxmint.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://proxmint.com/status
- group: start
  title: ''
  type: Login
  url: https://proxmint.com/login
- group: auth
  href: https://artifacts.apis.io/proxmint/security/proxmint-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxmint-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxmint/security/proxmint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxmint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxmint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://proxmint.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://proxmint.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://proxmint.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxmint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxmint.com/privacy
created: '2026-11-11'
description: Proxmint sells residential, premium residential, datacenter and mobile HTTP and SOCKS5 proxies, billed per GB of traffic through prepaid packs that never expire, with no subscription. It targets by country, state, city, ZIP and ASN with rotating or sticky sessions, and exposes a customer API for account, usage and proxy-line generation plus a hosted remote MCP server at proxmint.com/api/mcp for AI assistants, where pricing is open and account tools need a Bearer API key or sign-in.
image: https://proxmint.com/opengraph-image?bef0a749c7214fc4
json_schemas:
- name: Account
  property_count: 2
  slug: proxmint-account
- name: Check
  property_count: 7
  slug: proxmint-check
- name: GeoIp
  property_count: 11
  slug: proxmint-geo-ip
- name: Pricing
  property_count: 3
  slug: proxmint-pricing
- name: ProxiesRequest
  property_count: 11
  slug: proxmint-proxies-request
- name: Proxies
  property_count: 5
  slug: proxmint-proxies
- name: ProxyPage
  property_count: 4
  slug: proxmint-proxy-page
jsonld:
- class_count: 13
  name: Proxmint Context
  property_count: 55
  slug: proxmint-context
layout: provider
mcp_servers:
- description: Remote MCP server at proxmint.com requiring an API key; 6 tools listed.
  name: Proxmint MCP server
  slug: proxmint-mcp-server
modified: '2026-12-03'
name: Proxmint
nav: Providers
network: true
overview: 'Proxmint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Customer API, Free proxies API, Geolocation API, and 1 more. Tagged areas include Company, Proxy, Web Scraping, Billing, and Geo-Targeting.


  The Proxmint catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proxmint''s developer surface includes authentication, support, documentation, getting-started guide, pricing, and 28 more developer resources.'
plans:
- name: Proxmint Plans Pricing
  plan_count: 9
  slug: proxmint-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Proxmint API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: proxmint-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.66
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 50.5
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Proxmint Authentication
  slug: proxmint-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Proxmint Domain Security
  slug: proxmint-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Proxmint Vulnerability Disclosure
  slug: proxmint-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proxmint
tags:
- Company
- Proxy
- Web Scraping
- Billing
- Geo-Targeting
website: https://proxmint.com/
---
