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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 7
  name: CertIndex Agentic Access
  operation_count: 113
  slug: ctindex-io-agentic-access
  summary_line: 113 operations · 49 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Hosted Streamable HTTP MCP server exposing CertIndex Certificate Transparency search tools (certificate search, certificate detail, domain certificates, subdomains, latest and expiring certificates, u
  name: CertIndex MCP Server
  slug: certindex-mcp
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The alerts API from CertIndex, for alerts.
  name: CertIndex Alerts API
  slug: ctindex-io-alerts-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The audit API from CertIndex, for audit.
  name: CertIndex Audit API
  slug: ctindex-io-audit-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The auth API from CertIndex, for auth.
  name: CertIndex Auth API
  slug: ctindex-io-auth-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The billing API from CertIndex, for billing.
  name: CertIndex Billing API
  slug: ctindex-io-billing-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The cases API from CertIndex, for cases.
  name: CertIndex Cases API
  slug: ctindex-io-cases-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The certificates API from CertIndex, for certificates.
  name: CertIndex Certificates API
  slug: ctindex-io-certificates-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The demo API from CertIndex, for demo.
  name: CertIndex Demo API
  slug: ctindex-io-demo-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The domains API from CertIndex, for domains.
  name: CertIndex Domains API
  slug: ctindex-io-domains-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The exports API from CertIndex, for exports.
  name: CertIndex Exports API
  slug: ctindex-io-exports-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The firehose API from CertIndex, for firehose.
  name: CertIndex Firehose API
  slug: ctindex-io-firehose-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The health API from CertIndex, for health.
  name: CertIndex Health API
  slug: ctindex-io-health-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The high-assurance API from CertIndex, for high-assurance.
  name: CertIndex High Assurance API
  slug: ctindex-io-high-assurance-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The keys API from CertIndex, for keys.
  name: CertIndex Keys API
  slug: ctindex-io-keys-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The license API from CertIndex, for license.
  name: CertIndex License API
  slug: ctindex-io-license-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The mcp API from CertIndex, for mcp.
  name: CertIndex MCP API
  slug: ctindex-io-mcp-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The mcp-oauth API from CertIndex, for mcp-oauth.
  name: CertIndex MCP OAUTH API
  slug: ctindex-io-mcp-oauth-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The me API from CertIndex, for me.
  name: CertIndex Me API
  slug: ctindex-io-me-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The provisioned-domains API from CertIndex, for provisioned-domains.
  name: CertIndex Provisioned Domains API
  slug: ctindex-io-provisioned-domains-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The status API from CertIndex, for status.
  name: CertIndex Status API
  slug: ctindex-io-status-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The stream API from CertIndex, for stream.
  name: CertIndex Stream API
  slug: ctindex-io-stream-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The subdomains API from CertIndex, for subdomains.
  name: CertIndex Subdomains API
  slug: ctindex-io-subdomains-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The sweeps API from CertIndex, for sweeps.
  name: CertIndex Sweeps API
  slug: ctindex-io-sweeps-api
- baseURL: https://api.ctindex.io
  baseurl_source: declared
  description: The usage API from CertIndex, for usage.
  name: CertIndex Usage API
  slug: ctindex-io-usage-api
artifact_total: 45
asyncapis:
- description: ''
  name: Ctindex Io Webhooks
  slug: ctindex-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/ctindex-io/asyncapi/ctindex-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ctindex-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ctindex-io/agentic-access/ctindex-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ctindex-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ctindex-io/rate-limits/ctindex-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ctindex-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ctindex-io/plans/ctindex-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctindex-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/rules/ctindex-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ctindex-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/json-ld/ctindex-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ctindex-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ctindex-io/vocabulary/ctindex-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ctindex-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ctindex-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/data-model/ctindex-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ctindex-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ctindex-io/changelog/ctindex-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ctindex-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/conventions/ctindex-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctindex-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ctindex.io/security
- group: auth
  href: https://artifacts.apis.io/ctindex-io/scopes/ctindex-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ctindex-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.ctindex.io/docs/resources/changelog
- group: design
  href: https://artifacts.apis.io/ctindex-io/lifecycle/ctindex-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctindex-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/errors/ctindex-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ctindex-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ctindex-io/conformance/ctindex-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctindex-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/ctindex-io/mcp/ctindex-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ctindex-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ctindex-io/mcp/ctindex-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctindex-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ctindex-io/well-known/ctindex-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ctindex-io-security.txt
- group: auth
  href: https://artifacts.apis.io/ctindex-io/well-known/ctindex-io-ctindex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ctindex-io-ctindex-security.txt
- group: auth
  href: https://artifacts.apis.io/ctindex-io/well-known/ctindex-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ctindex-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/ctindex-io/well-known/ctindex-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctindex-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctindex-io/hosts/ctindex-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ctindex-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ctindex-io/integrations/ctindex-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ctindex-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ctindex-io/vendors/ctindex-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ctindex-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ctindex-io/packages/ctindex-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ctindex-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ctindex-io/packages/ctindex-io-packages.yml
  title: ''
  type: Packages
  url: packages/ctindex-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ctindex-io/authentication/ctindex-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctindex-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ctindex-io/security/ctindex-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ctindex-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ctindex-io/security/ctindex-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ctindex-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ctindex-io/security/ctindex-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctindex-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ctindex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ctindex.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.ctindex.io/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ctindex.io/app
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ctindex.io/docs/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.ctindex.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ctindex.io/docs/resources/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/certindex
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ctindex.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ctindex.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ctindex.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.ctindex.io/app/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ctindex.io
- group: operate
  title: ''
  type: Support
  url: https://www.ctindex.io/support
- group: auth
  title: ''
  type: Security
  url: https://www.ctindex.io/security
- group: other
  title: ''
  type: Subprocessors
  url: https://www.ctindex.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.ctindex.io/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ctindex.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.ctindex.io/dpa
- group: operate
  title: ''
  type: SLA
  url: https://www.ctindex.io/sla
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.ctindex.io/aup
created: '2026-12-24'
description: CertIndex (ctindex.io) is a Certificate Transparency log indexer for developers, security researchers and AI agents. It ingests certificates directly from public CT logs into its own index and exposes them through a REST API at api.ctindex.io (certificate search, per-domain certificate inventories, subdomain enumeration and deltas, expiring-certificate lookups, bulk NDJSON exports, webhook alert subscriptions, an SSE firehose and usage reporting) and through a hosted Streamable HTTP MCP server at api.ctindex.io/mcp, authenticated by API key or OAuth. Typical uses are brand and phishing monitoring, attack-surface discovery, PKI hygiene and bug-bounty recon.
image: https://www.ctindex.io/og-home.png
json_schemas:
- name: CertificateDetail
  property_count: 34
  slug: ctindex-io-certificate-detail
- name: DomainLatestCertificateDetail
  property_count: 43
  slug: ctindex-io-domain-latest-certificate-detail
- name: IngestionFreshness
  property_count: 83
  slug: ctindex-io-ingestion-freshness
- name: MCPSubdomainResponse
  property_count: 28
  slug: ctindex-io-mcpsubdomain-response
- name: SubdomainResponse
  property_count: 19
  slug: ctindex-io-subdomain-response
- name: CertificateDetail
  property_count: 34
  slug: ctindex-io-v1-certificate-detail
jsonld:
- class_count: 120
  name: Ctindex Io Context
  property_count: 521
  slug: ctindex-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.ctindex.io requiring OAuth; 8 tools listed.
  name: CertIndex
  slug: certindex
modified: '2026-12-24'
name: CertIndex
nav: Providers
network: true
overview: 'CertIndex publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Alerts API, Audit API, Auth API, and 21 more. Tagged areas include Company, Certificate Transparency, TLS, Security, and Attack Surface Management.


  The CertIndex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CertIndex''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 46 more developer resources.'
plans:
- name: CertIndex Plans Pricing
  plan_count: 5
  slug: ctindex-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 22
  name: CertIndex Rate Limits
  slug: ctindex-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CertIndex API Rules
  rule_count: 49
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 11
  slug: ctindex-io-rules
scopes:
- name: CertIndex Scopes
  scope_count: 1
  slug: ctindex-io-scopes
  summary_line: 1 scope · authorization_code
score:
  band: exemplar
  composite: 78.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.84
      facet: regulatory
      mean: 15.1
      score: 60.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 69.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.15
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 75.0
    developer_ergonomics: 64.5
    discoverability: 78.3
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 47.8
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: CertIndex Authentication
  slug: ctindex-io-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CertIndex Domain Security
  slug: ctindex-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CertIndex Vulnerability Disclosure
  slug: ctindex-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CertIndex Trust Center
  slug: ctindex-io-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: ctindex-io-enumerate-subdomains
  slug: ctindex-io-enumerate-subdomains
  url: https://artifacts.apis.io/ctindex-io/skills/ctindex-io-enumerate-subdomains.md
- name: ctindex-io-monitor-new-certificates
  slug: ctindex-io-monitor-new-certificates
  url: https://artifacts.apis.io/ctindex-io/skills/ctindex-io-monitor-new-certificates.md
- name: ctindex-io-search-certificates
  slug: ctindex-io-search-certificates
  url: https://artifacts.apis.io/ctindex-io/skills/ctindex-io-search-certificates.md
slug: ctindex-io
tags:
- Company
- Certificate Transparency
- TLS
- Security
- Attack Surface Management
- MCP
- Subdomain Discovery
- PKI
website: https://ctindex.io/
---
