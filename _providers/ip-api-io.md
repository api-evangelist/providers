---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: true
  source:
  - '{''url'': ''https://ip-api.io/'', ''status'': 200, ''note'': ''pricing JSON-LD Offer Free EUR 0.00: 1,000 IP requests and 100 advanced email validation requests per month; paid Small EUR 10 and up''}'
  - '{''url'': ''https://ip-api.io/openapi.json'', ''status'': 200, ''note'': ''securitySchemes ApiKeyAuth type apiKey, in query, name api_key (free key generated on signup)''}'
  - '{''url'': ''https://ip-api.io/docs/mcp'', ''status'': 200, ''note'': ''hosted MCP uses Streamable HTTP at https://ip-api.io/mcp; api_key passed as a tool argument''}'
  - '{''note'': ''Owner correction, dev@oddbench.co 2026-12-05: Free plan EUR 0/month, 1,000 IP + 100 email validations per billing month; account and API key required''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IP-API.io Agentic Access
  operation_count: 24
  slug: ip-api-io-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- description: IP-API.io provides IP geolocation, security analysis, email validation and related services as documented in the OpenAPI spec.
  name: IP-API.io API
  slug: ip-apiio-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Advanced email validation service with comprehensive deliverability analysis and SMTP verification. **Advanced Validation Features**: - Real-time SMTP server verification - Inbox reachability testing '
  name: IP-API.io Advanced Email Validation API
  slug: ip-api-io-advanced-email-validation-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: The Asn API from IP-API.io, for asn.
  name: IP-API.io Asn API
  slug: ip-api-io-asn-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: Autonomous System Number lookup by IP address
  name: IP-API.io ASN Lookup API
  slug: ip-api-io-asn-lookup-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: DNS record lookup tools
  name: IP-API.io DNS Lookup API
  slug: ip-api-io-dns-lookup-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: Domain analysis and information APIs
  name: IP-API.io Domain Analysis API
  slug: ip-api-io-domain-analysis-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: The Email API from IP-API.io, for email.
  name: IP-API.io Email API
  slug: ip-api-io-email-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Comprehensive email validation and analysis service for fraud prevention and data quality. **Validation Features**: - RFC 5322/5321 syntax compliance checking - Real-time MX record verification - Disp'
  name: IP-API.io Email Validation API
  slug: ip-api-io-email-validation-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: The Ip API from IP-API.io, for ip.
  name: IP-API.io Ip API
  slug: ip-api-io-ip-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Advanced IP address intelligence service providing geolocation, security analysis, and threat detection. **Core Features**: - High-precision geolocation (city-level accuracy) - Real-time timezone and '
  name: IP-API.io IP Geolocation & Security API
  slug: ip-api-io-ip-geolocation-security-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Real-time IP reputation scoring that combines VPN, proxy, Tor, datacenter, and threat intelligence signals into a single composite score. **Reputation Score Range**: 0.0–1.0 (displayed as 0–100; highe'
  name: IP-API.io IP Reputation API
  slug: ip-api-io-ip-reputation-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Rate limit and quota information service providing real-time usage statistics and subscription details. **Features**: - Current quota usage for IP and Email APIs - Remaining requests in the current bi'
  name: IP-API.io Rate Limit Information API
  slug: ip-api-io-rate-limit-information-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Advanced fraud detection API that calculates risk scores for IP addresses and email addresses. **Risk Score Range**: 0.0-1.0 (higher = more risky) - 0.8-1.0: Very High Risk (immediate review recommend'
  name: IP-API.io Risk Score API
  slug: ip-api-io-risk-score-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: The Risk Score API from IP-API.io, for risk score.
  name: IP-API.io Risk Score API
  slug: ip-api-io-risk-score-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: 'Real-time Tor exit node detection. Checks whether an IP address is a known Tor exit node using live Tor consensus data updated every hour. **Data source**: Tor Project''s official exit node list. **Use'
  name: IP-API.io Tor Detection API
  slug: ip-api-io-tor-detection-api-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: The Usage API from IP-API.io, for usage.
  name: IP-API.io Usage API
  slug: ip-api-io-usage-api
- baseURL: https://ip-api.io
  baseurl_source: declared
  description: API usage statistics and consumption history
  name: IP-API.io Usage Statistics API
  slug: ip-api-io-usage-statistics-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/ip-api-io/agentic-access/ip-api-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ip-api-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ip-api-io/errors/ip-api-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ip-api-io-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/ip-api-io/authentication/ip-api-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ip-api-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ip-api-io/rules/ip-api-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ip-api-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ip-api-io/json-ld/ip-api-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ip-api-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ip-api-io/vocabulary/ip-api-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ip-api-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ip-api-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ip-api-io/data-model/ip-api-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ip-api-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ip-api-io/conformance/ip-api-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ip-api-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ip-api-io/llms/ip-api-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ip-api-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ip-api-io/mcp/ip-api-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ip-api-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ip-api-io/mcp/ip-api-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ip-api-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/ip-api-io/hosts/ip-api-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ip-api-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ip-api-io/vendors/ip-api-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ip-api-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ip-api-io/packages/ip-api-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ip-api-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ip-api-io/packages/ip-api-io-packages.yml
  title: ''
  type: Packages
  url: packages/ip-api-io-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ip-api-io
- group: company
  title: ''
  type: Blog
  url: https://ip-api.io/blog
- group: auth
  href: https://artifacts.apis.io/ip-api-io/security/ip-api-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ip-api-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ip-api.io
- group: docs
  title: ''
  type: Documentation
  url: https://ip-api.io/api-docs.html
created: '2026-11-29'
description: IP-API.io provides a real‑time IP geolocation, VPN/proxy detection, and email validation API. Developers can query a single endpoint to receive detailed location data, security risk scores, and email deliverability insights. The service offers a free tier of 1,000 IP lookups and 100 email validations per month, with paid plans for higher volume. It includes comprehensive documentation, SDKs for multiple languages, and a developer portal for easy integration.
image: https://ip-api.io/og-home.png
json_schemas:
- name: GetApiV1AsnAsAsnResponse
  property_count: 7
  slug: ip-api-io-get-api-v1-asn-as-asn-response
- name: GetApiV1EmailEmailResponse
  property_count: 8
  slug: ip-api-io-get-api-v1-email-email-response
- name: GetApiV1IpIpResponse
  property_count: 24
  slug: ip-api-io-get-api-v1-ip-ip-response
- name: GetApiV1RiskScoreIpResponse
  property_count: 15
  slug: ip-api-io-get-api-v1-risk-score-ip-response
- name: GetApiV1UsageStatsResponse
  property_count: 3
  slug: ip-api-io-get-api-v1-usage-stats-response
- name: GetApiV1UsageSummaryResponse
  property_count: 3
  slug: ip-api-io-get-api-v1-usage-summary-response
jsonld:
- class_count: 7
  name: Ip Api Io Context
  property_count: 50
  slug: ip-api-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ip-api.io requiring an API key.
  name: IP-API.io MCP Server
  slug: ip-api-io-mcp-yml
modified: '2026-12-06'
name: IP-API.io
nav: Providers
network: true
overview: 'IP-API.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Advanced Email Validation API, Asn API, ASN Lookup API, and 14 more. Tagged areas include Company, IP Geolocation, VPN Detection, Email Verification, and Security.


  The IP-API.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IP-API.io''s developer surface includes authentication, engineering blog, documentation, and 18 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: IP-API.io API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 6
  slug: ip-api-io-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 35.3
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ip-api-io/ip-api-io-2026-12-08T221201.png
security:
- kind: authentication
  name: IP-API.io Authentication
  slug: ip-api-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IP-API.io Domain Security
  slug: ip-api-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ip-api-io-domain-age-check
  slug: ip-api-io-domain-age-check
  url: https://artifacts.apis.io/ip-api-io/skills/ip-api-io-domain-age-check.md
- name: ip-api-io-validate-emails
  slug: ip-api-io-validate-emails
  url: https://artifacts.apis.io/ip-api-io/skills/ip-api-io-validate-emails.md
slug: ip-api-io
tags:
- Company
- IP Geolocation
- VPN Detection
- Email Verification
- Security
website: https://ip-api.io
---
