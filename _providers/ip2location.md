---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IP2Location Agentic Access
  operation_count: 4
  slug: ip2location-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 5
apis:
- description: 'The classic IP2Location.com IP geolocation web service at https://api.ip2location.com/v2/, still available alongside IP2Location.io. Sold in credit packages, including a 5,000-credit trial, per https:'
  name: IP2Location Web Service (classic)
  slug: ip2location-web-service
- description: IP2Location.com batch service that returns geolocation data for an uploaded list of IP addresses. Priced per batch size (BS-Trial 100 IPs free, BS $99 for 5,000, BS10X $891 for 50,000, BS50X $3,960 fo
  name: IP2Location Batch IP Geolocation Service
  slug: ip2location-batch-service
- description: Hosted streamable-HTTP MCP server and open-source local server exposing IP geolocation lookup to AI agents.
  name: IP2Location.io MCP Server
  slug: mcp
- baseURL: https://bulk.ip2location.io
  baseurl_source: declared
  description: Look up up to 1,000 IP addresses in one request.
  name: IP2Location Bulk IP Geolocation API
  slug: ip2location-bulk-ip-geolocation-api
- baseURL: https://api.ip2whois.com/v2
  baseurl_source: declared
  description: Look up registration and contact data for a domain name.
  name: IP2Location Domain WHOIS API
  slug: ip2location-domain-whois-api
- baseURL: https://domains.ip2whois.com
  baseurl_source: declared
  description: List the domain names hosted on an IP address.
  name: IP2Location Hosted Domain API
  slug: ip2location-hosted-domain-api
- baseURL: https://api.ip2location.io
  baseurl_source: declared
  description: Look up geolocation, network, mobile and proxy data for an IP address.
  name: IP2Location IP Geolocation API
  slug: ip2location-ip-geolocation-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/ip2location/capabilities/ip2location-capability-edges.yml
  title: IP2Location Business Capability Map
  type: CapabilityMap
  url: capabilities/ip2location-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ip2location/agentic-access/ip2location-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ip2location-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ip2location/rate-limits/ip2location-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ip2location-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ip2location/plans/ip2location-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ip2location-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ip2location/rules/ip2location-rules.yml
  title: ''
  type: Spectral
  url: rules/ip2location-rules.yml
- group: design
  href: https://artifacts.apis.io/ip2location/json-ld/ip2location-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ip2location-context.jsonld
- group: design
  href: https://artifacts.apis.io/ip2location/vocabulary/ip2location-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ip2location-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ip2location/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ip2location/data-model/ip2location-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ip2location-data-model.yml
- group: build
  href: https://artifacts.apis.io/ip2location/cli/ip2location-cli.yml
  title: ''
  type: CLI
  url: cli/ip2location-cli.yml
- group: design
  href: https://artifacts.apis.io/ip2location/conventions/ip2location-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ip2location-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ip2location/authentication/ip2location-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ip2location-authentication.yml
- group: design
  href: https://artifacts.apis.io/ip2location/lifecycle/ip2location-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ip2location-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ip2location/errors/ip2location-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip2location-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ip2location/errors/ip2location-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip2location-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ip2location/conformance/ip2location-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip2location-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ip2location/llms/ip2location-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip2location-llms.txt
- group: build
  href: https://artifacts.apis.io/ip2location/mcp/ip2location-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ip2location-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ip2location/mcp/ip2location-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ip2location-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ip2location/well-known/ip2location-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ip2location-well-known.yml
- group: other
  href: https://artifacts.apis.io/ip2location/hosts/ip2location-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip2location-hosts.yml
- group: build
  href: https://artifacts.apis.io/ip2location/integrations/ip2location-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ip2location-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ip2location/vendors/ip2location-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ip2location-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip2location/packages/ip2location-packages.yml
  title: ''
  type: Packages
  url: packages/ip2location-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ip2location.io/documentation
- group: company
  title: ''
  type: Website
  url: https://www.ip2location.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ip2location.io/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.ip2location.io/ip2location-documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ip2location.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ip2location.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.ip2location.io/log-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ip2location.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ip2location.io/privacy-policy
- group: operate
  title: ''
  type: SLA
  url: https://www.ip2location.io/service-level-agreement
- group: company
  title: ''
  type: Blog
  url: https://blog.ip2location.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ip2location
- group: build
  title: ''
  type: SDKs
  url: https://www.ip2location.io/development-libraries
- group: build
  title: ''
  type: Integrations
  url: https://www.ip2location.io/integrations
- group: operate
  title: ''
  type: Support
  url: https://www.ip2location.io/contact-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ip2location.io/
- group: operate
  title: IP2Location.com web service status
  type: StatusPage
  url: https://status.ip2location.com/
- group: agent
  title: IP2Location.com llms.txt
  type: LLMsTxt
  url: https://www.ip2location.com/llms.txt
- group: agent
  title: IP2Location.com llms-full.txt
  type: LLMsFullTxt
  url: https://www.ip2location.com/llms-full.txt
- group: agent
  title: IP2Location.io llms.txt
  type: LLMsTxt
  url: https://www.ip2location.io/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ip2location.io/development-libraries
- group: auth
  title: Data Processing Agreement
  type: Compliance
  url: https://www.ip2location.io/dpa
- group: build
  title: IP2Location.io CLI
  type: SourceCode
  url: https://github.com/ip2location/ip2location-io-cli
- group: auth
  href: https://artifacts.apis.io/ip2location/security/ip2location-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip2location-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: IP2Location (Hexasoft Development Sdn. Bhd.) provides IP intelligence. Its current hosted API is IP2Location.io, which offers an IP Geolocation API (country, region, city, coordinates, ISP, ASN, proxy and security signals for IPv4 and IPv6), a Bulk IP Geolocation API, and the IP2WHOIS Domain WHOIS and Hosted Domain APIs, on free and paid keyed plans with limited keyless access. It also publishes official SDKs, a CLI, and a hosted and local MCP server, alongside the classic IP2Location downloadable databases.
image: https://cdn.ip2location.com/assets/img/icon.png
json_schemas:
- name: BulkIPGeolocationResponse
  property_count: 0
  slug: ip2location-bulk-ipgeolocation-response
- name: DomainWHOISResponse
  property_count: 14
  slug: ip2location-domain-whoisresponse
- name: HostedDomainResponse
  property_count: 6
  slug: ip2location-hosted-domain-response
- name: IPGeolocationResponse
  property_count: 38
  slug: ip2location-ipgeolocation-response
jsonld:
- class_count: 15
  name: Ip2Location Context
  property_count: 111
  slug: ip2location-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ip2location.io requiring an API key; 1 tool listed.
  name: IP2Location.io MCP Server
  slug: ip2location-io
modified: '2026-12-06'
name: IP2Location
nav: Providers
network: true
overview: 'IP2Location publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bulk IP Geolocation API, Domain WHOIS API, Hosted Domain API, and 4 more. Tagged areas include IP Geolocation, IP Intelligence, WHOIS, Proxy Detection, and Public APIs.


  The IP2Location catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IP2Location''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, pricing, signup flow, and 42 more developer resources.'
plans:
- name: IP2Location Plans Pricing
  plan_count: 4
  slug: ip2location-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: IP2Location Rate Limits
  slug: ip2location-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: IP2Location API Rules
  rule_count: 71
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 3
  slug: ip2location-rules
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 77.2
    catalog_earned_first_party: 20.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 82.1
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 31.0
  previous_composite: 63.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ip2location/ip2location-2026-06-20T183542.png
security:
- kind: authentication
  name: IP2Location Authentication
  slug: ip2location-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: IP2Location Domain Security
  slug: ip2location-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: domain-whois
  slug: ip2location-domain-whois
  url: https://artifacts.apis.io/ip2location/skills/ip2location-domain-whois.md
- name: ip-geolocation-lookup
  slug: ip2location-ip-geolocation-lookup
  url: https://artifacts.apis.io/ip2location/skills/ip2location-ip-geolocation-lookup.md
slug: ip2location
tags:
- IP Geolocation
- IP Intelligence
- WHOIS
- Proxy Detection
- Public APIs
website: https://www.ip2location.com
---
