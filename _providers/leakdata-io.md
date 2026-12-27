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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: LeakData Agentic Access
  operation_count: 8
  slug: leakdata-io-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: Security alert delivery data.
  name: LeakData Alerts API
  slug: leakdata-io-alerts-api
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: Domain monitoring summaries.
  name: LeakData Domains API
  slug: leakdata-io-domains-api
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: Read-only verified-domain attack surface evidence.
  name: LeakData EASM API
  slug: leakdata-io-easm-api
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: K-anonymity password hash-prefix checks.
  name: LeakData Password API
  slug: leakdata-io-password-api
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: Breach exposure search operations.
  name: LeakData Search API
  slug: leakdata-io-search-api
- baseURL: https://leakdata.io/api/v1
  baseurl_source: declared
  description: Read-only impersonation candidates of an owned social monitor.
  name: LeakData Social API
  slug: leakdata-io-social-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/leakdata-io/capabilities/leakdata-io-capability-edges.yml
  title: LeakData Business Capability Map
  type: CapabilityMap
  url: capabilities/leakdata-io-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leakdata.io/terms
- group: agent
  href: https://artifacts.apis.io/leakdata-io/agentic-access/leakdata-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leakdata-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/leakdata-io/plans/leakdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leakdata-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leakdata-io/rules/leakdata-io-rules.yml
  title: ''
  type: Spectral
  url: rules/leakdata-io-rules.yml
- group: design
  href: https://artifacts.apis.io/leakdata-io/json-ld/leakdata-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leakdata-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/leakdata-io/vocabulary/leakdata-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leakdata-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leakdata-io/data-model/leakdata-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leakdata-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/leakdata-io/security/leakdata-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/leakdata-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/leakdata-io/errors/leakdata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leakdata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leakdata-io/conformance/leakdata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leakdata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leakdata-io/mcp/leakdata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leakdata-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leakdata-io/well-known/leakdata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leakdata-io-security.txt
- group: agent
  href: https://artifacts.apis.io/leakdata-io/well-known/leakdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leakdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/leakdata-io/hosts/leakdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leakdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/leakdata-io/vendors/leakdata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leakdata-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://leakdata.io/login
- group: company
  title: ''
  type: Blog
  url: https://leakdata.io/blog
- group: auth
  href: https://artifacts.apis.io/leakdata-io/authentication/leakdata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leakdata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leakdata-io/security/leakdata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leakdata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leakdata-io/security/leakdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leakdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leakdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://leakdata.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://leakdata.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leakdata.io/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://leakdata.io/.well-known/agent-skills/index.json
created: '2026-11-15'
description: LeakData provides data breach intelligence and digital risk management services, helping organizations monitor, assess, and mitigate exposure of compromised credentials, personal data, and digital assets. The platform offers account security checks, password strength analysis, social media monitoring, and enterprise digital risk solutions, delivering real‑time alerts and actionable insights to reduce breach impact and improve security posture.
image: https://leakdata.io/og/site/home.png?locale=en&ogv=4
json_schemas:
- name: AlertsResponse
  property_count: 7
  slug: leakdata-io-alerts-response
- name: DomainsResponse
  property_count: 4
  slug: leakdata-io-domains-response
- name: PasswordPrefixResponse
  property_count: 3
  slug: leakdata-io-password-prefix-response
- name: SearchRequest
  property_count: 2
  slug: leakdata-io-search-request
- name: SearchResponse
  property_count: 7
  slug: leakdata-io-search-response
jsonld:
- class_count: 8
  name: Leakdata Io Context
  property_count: 30
  slug: leakdata-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at leakdata.io.
  name: LeakData MCP Server
  slug: leakdata-io-mcp-yml
modified: '2026-11-15'
name: LeakData
nav: Providers
network: true
overview: 'LeakData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alerts API, Domains API, EASM API, and 3 more. Tagged areas include Data Breaches, Digital Risk, Cybersecurity, Monitoring, and Intelligence.


  The LeakData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LeakData''s developer surface includes engineering blog, authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: LeakData Plans Pricing
  plan_count: 4
  slug: leakdata-io-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: LeakData API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 4
  slug: leakdata-io-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 47.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.13
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 29.5
    discoverability: 78.3
    operational_transparency: 9.5
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leakdata-io/leakdata-io-2026-12-08T224158.png
security:
- kind: authentication
  name: LeakData Authentication
  slug: leakdata-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: LeakData Domain Security
  slug: leakdata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LeakData Vulnerability Disclosure
  slug: leakdata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: leakdata-io-search
  slug: leakdata-io-search
  url: https://artifacts.apis.io/leakdata-io/skills/leakdata-io-search.md
slug: leakdata-io
tags:
- Data Breaches
- Digital Risk
- Cybersecurity
- Monitoring
- Intelligence
website: https://leakdata.io/
---
