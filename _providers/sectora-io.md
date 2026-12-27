---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Sectora Agentic Access
  operation_count: 8
  slug: sectora-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.sectora.io/api/v1
  baseurl_source: declared
  description: Software Composition Analysis scans analyze your project dependencies for known vulnerabilities, license compliance issues, and outdated packages.
  name: Sectora SCA API
  slug: sectora-io-sca-api
- baseURL: https://api.sectora.io/api/v1
  baseurl_source: declared
  description: 'Create, list, and manage security scans. Sectora supports multiple scan types including DAST (Dynamic Application Security Testing), API security testing, SCA (Software Composition Analysis), secrets '
  name: Sectora Scans API
  slug: sectora-io-scans-api
- baseURL: https://api.sectora.io/api/v1
  baseurl_source: declared
  description: Secret detection scans identify exposed credentials, API keys, tokens, and other sensitive data in source code and repositories.
  name: Sectora Secrets API
  slug: sectora-io-secrets-api
- baseURL: https://api.sectora.io/api/v1
  baseurl_source: declared
  description: Query and manage vulnerability findings across all scans. Vulnerabilities are categorized by severity (critical, high, medium, low, info) and include detailed evidence, remediation guidance, and CVE/C
  name: Sectora Vulnerabilities API
  slug: sectora-io-vulnerabilities-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/sectora-io/capabilities/sectora-io-capability-edges.yml
  title: Sectora Business Capability Map
  type: CapabilityMap
  url: capabilities/sectora-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sectora-io/agentic-access/sectora-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sectora-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sectora-io/rate-limits/sectora-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sectora-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sectora-io/rules/sectora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sectora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sectora-io/json-ld/sectora-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sectora-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sectora-io/vocabulary/sectora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sectora-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sectora-io/data-model/sectora-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sectora-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/sectora-io/errors/sectora-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sectora-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sectora-io/conformance/sectora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sectora-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sectora-io/llms/sectora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sectora-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sectora-io/mcp/sectora-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sectora-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sectora-io/well-known/sectora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sectora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sectora-io/hosts/sectora-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sectora-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sectora-io/vendors/sectora-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sectora-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sectora.io/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://sectora.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sectora.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sectora.io/pricing
- group: start
  title: ''
  type: Login
  url: https://sectora.io/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://sectora.io/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sectora.io/
- group: auth
  href: https://artifacts.apis.io/sectora-io/authentication/sectora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sectora-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sectora-io/security/sectora-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sectora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sectora-io/security/sectora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sectora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sectora.io/
created: '2026-11-23'
description: Sectora provides a multi-layer application security platform offering DAST, API security, supply chain analysis, secrets detection, vibe coding risk scoring, and PR security gates. It helps organizations protect their software supply chain, detect vulnerabilities early, and enforce security policies across development pipelines.
image: https://sectora.io/og-image.png
json_schemas:
- name: CreateScanRequest
  property_count: 4
  slug: sectora-io-create-scan-request
- name: CreateSCAScanRequest
  property_count: 3
  slug: sectora-io-create-scascan-request
- name: CreateSecretsScanRequest
  property_count: 3
  slug: sectora-io-create-secrets-scan-request
- name: PaginatedResponse
  property_count: 5
  slug: sectora-io-paginated-response
- name: Scan
  property_count: 11
  slug: sectora-io-scan
- name: Vulnerability
  property_count: 14
  slug: sectora-io-vulnerability
jsonld:
- class_count: 8
  name: Sectora Io Context
  property_count: 38
  slug: sectora-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sectora.io requiring an API key.
  name: Sectora MCP Server
  slug: sectora-io-mcp-yml
modified: '2026-11-23'
name: Sectora
nav: Providers
network: true
overview: 'Sectora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including SCA API, Scans API, Secrets API, and 1 more. Tagged areas include Application Security, SAST, DAST, WAF, and Browser Shield.


  The Sectora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sectora''s developer surface includes pricing, getting-started guide, documentation, authentication, and 21 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 3
  name: Sectora Rate Limits
  slug: sectora-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Sectora API Rules
  rule_count: 71
  severity_counts:
    error: 69
    hint: 0
    info: 1
    warn: 1
  slug: sectora-io-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sectora Authentication
  slug: sectora-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sectora Domain Security
  slug: sectora-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sectora Vulnerability Disclosure
  slug: sectora-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: sectora-io
tags:
- Application Security
- SAST
- DAST
- WAF
- Browser Shield
- Supply Chain Security
- API Security
- Threat Intelligence
website: https://sectora.io/
---
