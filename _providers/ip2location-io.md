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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: IP2Location.io Agentic Access
  operation_count: 4
  slug: ip2location-io-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 3
apis:
- baseURL: https://api.ip2location.io
  baseurl_source: declared
  description: Look up up to 1,000 IP addresses in one request.
  name: IP2Location.io Bulk IP Geolocation API
  slug: ip2location-io-bulk-ip-geolocation-api
- baseURL: https://api.ip2location.io
  baseurl_source: declared
  description: Look up registration and contact data for a domain name.
  name: IP2Location.io Domain WHOIS API
  slug: ip2location-io-domain-whois-api
- baseURL: https://api.ip2location.io
  baseurl_source: declared
  description: List the domain names hosted on an IP address.
  name: IP2Location.io Hosted Domain API
  slug: ip2location-io-hosted-domain-api
- baseURL: https://api.ip2location.io
  baseurl_source: declared
  description: Look up geolocation, network, mobile and proxy data for an IP address.
  name: IP2Location.io IP Geolocation API
  slug: ip2location-io-ip-geolocation-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/ip2location-io/agentic-access/ip2location-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ip2location-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ip2location-io/rate-limits/ip2location-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ip2location-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ip2location-io/plans/ip2location-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ip2location-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/rules/ip2location-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ip2location-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/json-ld/ip2location-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ip2location-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ip2location-io/vocabulary/ip2location-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ip2location-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ip2location-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/data-model/ip2location-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ip2location-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/ip2location-io/cli/ip2location-io-cli.yml
  title: ''
  type: CLI
  url: cli/ip2location-io-cli.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/conventions/ip2location-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ip2location-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/lifecycle/ip2location-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ip2location-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/errors/ip2location-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip2location-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/errors/ip2location-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip2location-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ip2location-io/conformance/ip2location-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip2location-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ip2location-io/overlays/ip2location-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ip2location-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ip2location-io/llms/ip2location-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip2location-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ip2location-io/mcp/ip2location-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ip2location-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ip2location-io/well-known/ip2location-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ip2location-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ip2location-io/hosts/ip2location-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ip2location-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ip2location-io/integrations/ip2location-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ip2location-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ip2location-io/vendors/ip2location-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ip2location-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip2location-io/packages/ip2location-io-packages.yml
  title: ''
  type: Packages
  url: packages/ip2location-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ip2location.io/solutions/security
- group: auth
  href: https://artifacts.apis.io/ip2location-io/authentication/ip2location-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ip2location-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ip2location-io/security/ip2location-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip2location-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ip2location.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ip2location.io/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.ip2location.io/ip2location-documentation
- group: build
  title: ''
  type: SDKs
  url: https://www.ip2location.io/development-libraries
- group: build
  title: ''
  type: CLI
  url: https://www.ip2location.io/cli
- group: agent
  title: ''
  type: MCPServer
  url: https://www.ip2location.io/mcp-server
- group: build
  title: ''
  type: Integrations
  url: https://www.ip2location.io/integrations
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
- group: operate
  title: ''
  type: Support
  url: https://www.ip2location.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://blog.ip2location.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ip2location
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ip2location.io/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.ip2location.io/service-level-agreement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ip2location.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ip2location.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ip2location
- group: other
  title: ''
  type: X
  url: https://www.x.com/ip2location
created: '2026-12-25'
description: IP2Location.io is the IP geolocation API service from IP2Location (Hexasoft Development Sdn. Bhd.). Its REST API returns the country, region, city, coordinates, ISP, ASN, domain and proxy/VPN detection data for an IPv4 or IPv6 address as JSON or XML. Alongside it the company runs a bulk IP lookup endpoint and the IP2WHOIS domain WHOIS API, and publishes client libraries, a CLI, an MCP server and no-code integrations. A free tier is available.
image: https://cdn.ip2location.io/assets/img/og-ip2locationio.png
json_schemas:
- name: BulkIPGeolocationResponse
  property_count: 0
  slug: ip2location-io-bulk-ipgeolocation-response
- name: DomainWHOISResponse
  property_count: 14
  slug: ip2location-io-domain-whoisresponse
- name: HostedDomainResponse
  property_count: 6
  slug: ip2location-io-hosted-domain-response
- name: IPGeolocationResponse
  property_count: 38
  slug: ip2location-io-ipgeolocation-response
jsonld:
- class_count: 15
  name: Ip2Location Io Context
  property_count: 111
  slug: ip2location-io-context
layout: provider
mcp_servers:
- description: ''
  name: IP2Location.io MCP Server
  slug: mcp-server
modified: '2026-12-25'
name: IP2Location.io
nav: Providers
network: true
overview: 'IP2Location.io publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bulk IP Geolocation API, Domain WHOIS API, Hosted Domain API, and 1 more. Tagged areas include Company, IP Geolocation, IP Intelligence, Proxy Detection, and Fraud Prevention.


  The IP2Location.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IP2Location.io''s developer surface includes CLI, authentication, documentation, API reference, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: IP2Location.io Plans Pricing
  plan_count: 4
  slug: ip2location-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: IP2Location.io Rate Limits
  slug: ip2location-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: IP2Location.io API Rules
  rule_count: 74
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 3
  slug: ip2location-io-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.1
    developer_ergonomics: 52.9
    discoverability: 80.0
    operational_transparency: 47.6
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: IP2Location.io Authentication
  slug: ip2location-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: IP2Location.io Domain Security
  slug: ip2location-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: domain-intelligence
  slug: ip2location-io-domain-intelligence
  url: https://artifacts.apis.io/ip2location-io/skills/ip2location-io-domain-intelligence.md
- name: geolocate-ip
  slug: ip2location-io-geolocate-ip
  url: https://artifacts.apis.io/ip2location-io/skills/ip2location-io-geolocate-ip.md
slug: ip2location-io
tags:
- Company
- IP Geolocation
- IP Intelligence
- Proxy Detection
- Fraud Prevention
- WHOIS
- Domains
- Cybersecurity
website: https://www.ip2location.io/
---
