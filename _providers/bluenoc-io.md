---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BlueNOC Agentic Access
  operation_count: 7
  slug: bluenoc-io-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- description: 'Official Streamable HTTP MCP server exposing read-only tools for the BlueNOC product overview, pricing model, price quotes, articles and contact details; also available as the bluenoc-mcp npm package '
  name: BlueNOC MCP Server
  slug: bluenoc-mcp-server
- baseURL: https://bluenoc.io
  baseurl_source: declared
  description: Published articles.
  name: BlueNOC Content API
  slug: bluenoc-io-content-api
- baseURL: https://bluenoc.io
  baseurl_source: declared
  description: What this API offers.
  name: BlueNOC Discovery API
  slug: bluenoc-io-discovery-api
- baseURL: https://bluenoc.io
  baseurl_source: declared
  description: How BlueNOC is priced.
  name: BlueNOC Pricing API
  slug: bluenoc-io-pricing-api
- baseURL: https://bluenoc.io
  baseurl_source: declared
  description: What BlueNOC is and who builds it.
  name: BlueNOC Product API
  slug: bluenoc-io-product-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/bluenoc-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bluenoc-io/agentic-access/bluenoc-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluenoc-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bluenoc-io/rate-limits/bluenoc-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluenoc-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bluenoc-io/plans/bluenoc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluenoc-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/rules/bluenoc-io-rules.yml
  title: ''
  type: Spectral
  url: rules/bluenoc-io-rules.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/json-ld/bluenoc-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluenoc-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluenoc-io/vocabulary/bluenoc-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluenoc-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/data-model/bluenoc-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluenoc-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/bluenoc-io/cli/bluenoc-io-cli.yml
  title: ''
  type: CLI
  url: cli/bluenoc-io-cli.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/conventions/bluenoc-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bluenoc-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/conventions/bluenoc-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluenoc-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/bluenoc-io/sandbox/bluenoc-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bluenoc-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://bluenoc.io/he/terms
- group: design
  href: https://artifacts.apis.io/bluenoc-io/lifecycle/bluenoc-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bluenoc-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/errors/bluenoc-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluenoc-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/errors/bluenoc-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluenoc-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluenoc-io/conformance/bluenoc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluenoc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bluenoc-io/llms/bluenoc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluenoc-io-llms.txt
- group: other
  href: https://artifacts.apis.io/bluenoc-io/a2a/bluenoc-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bluenoc-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/bluenoc-io/mcp/bluenoc-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/bluenoc-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/bluenoc-io/well-known/bluenoc-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bluenoc-io-security.txt
- group: agent
  href: https://artifacts.apis.io/bluenoc-io/well-known/bluenoc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluenoc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluenoc-io/hosts/bluenoc-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bluenoc-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bluenoc-io/integrations/bluenoc-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bluenoc-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bluenoc-io/vendors/bluenoc-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bluenoc-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/bluenoc-io/packages/bluenoc-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bluenoc-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bluenoc-io/packages/bluenoc-io-packages.yml
  title: ''
  type: Packages
  url: packages/bluenoc-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bluenoc-io/scopes/bluenoc-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bluenoc-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bluenoc-io/authentication/bluenoc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluenoc-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bluenoc-io/security/bluenoc-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluenoc-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluenoc-io/security/bluenoc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluenoc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluenoc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bluenoc.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bluenoc.io/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://bluenoc.io/he/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bluenoc.io/pricing.md
- group: start
  title: ''
  type: Login
  url: https://bluenoc.io/login
- group: start
  title: ''
  type: SignUp
  url: https://bluenoc.io/register/msp?fw=10&freq=6h&ret=30&billing=monthly
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluenoc.io/he/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluenoc.io/he/privacy
- group: operate
  title: ''
  type: Support
  url: https://bluenoc.io/he/contact
- group: other
  title: ''
  type: APICatalog
  url: https://bluenoc.io/.well-known/api-catalog
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://bluenoc.io/he/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bluenoc.io/he/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://bluenoc.io/he/privacy
created: '2026-12-24'
description: BlueNOC is continuous firewall security monitoring for MSPs and IT teams, built and operated by IP Computers Ltd. (Israel). It monitors Fortinet FortiGate and Check Point Quantum Spark firewalls with read-only credentials and no installed agent, correlating configuration, logs, traffic, VPN activity, firmware and threat intelligence into per-firewall findings with evidence, root cause and a recommended action. BlueNOC publishes a read-only public API (OpenAPI 3.1), an official remote MCP server, an Agent2Agent agent and a CLI exposing product, pricing, quote, article and contact facts.
image: https://bluenoc.io/og-image.png
json_schemas:
- name: ApiIndex
  property_count: 8
  slug: bluenoc-io-api-index
- name: ArticleList
  property_count: 2
  slug: bluenoc-io-article-list
- name: Company
  property_count: 10
  slug: bluenoc-io-company
- name: PricingModel
  property_count: 13
  slug: bluenoc-io-pricing-model
- name: Product
  property_count: 10
  slug: bluenoc-io-product
- name: Quote
  property_count: 7
  slug: bluenoc-io-quote
jsonld:
- class_count: 14
  name: Bluenoc Io Context
  property_count: 66
  slug: bluenoc-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at bluenoc.io over streamable HTTP; 5 tools listed.
  name: BlueNOC MCP Server
  slug: io-bluenoc-bluenoc
- description: ''
  name: BlueNOC MCP Server
  slug: server-card-json
modified: '2026-12-24'
name: BlueNOC
nav: Providers
network: true
overview: 'BlueNOC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Content API, Discovery API, Pricing API, and 2 more. Tagged areas include Company, Firewall, Security Monitoring, Network Security, and MSP.


  The BlueNOC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlueNOC''s developer surface includes CLI, sandbox, authentication, documentation, API reference, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: BlueNOC Plans Pricing
  plan_count: 4
  slug: bluenoc-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: BlueNOC Rate Limits
  slug: bluenoc-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: BlueNOC API Rules
  rule_count: 71
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 3
  slug: bluenoc-io-rules
scopes:
- name: BlueNOC Scopes
  scope_count: 2
  slug: bluenoc-io-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 65.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 15.1
      score: 52.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.3
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 38.1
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
    score: 52.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlueNOC Authentication
  slug: bluenoc-io-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: BlueNOC Domain Security
  slug: bluenoc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BlueNOC Vulnerability Disclosure
  slug: bluenoc-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: bluenoc-io-describe-bluenoc
  slug: bluenoc-io-describe-bluenoc
  url: https://artifacts.apis.io/bluenoc-io/skills/bluenoc-io-describe-bluenoc.md
- name: bluenoc-io-price-a-deployment
  slug: bluenoc-io-price-a-deployment
  url: https://artifacts.apis.io/bluenoc-io/skills/bluenoc-io-price-a-deployment.md
slug: bluenoc-io
tags:
- Company
- Firewall
- Security Monitoring
- Network Security
- MSP
- Fortinet
- Check Point
- MCP
- Pricing
website: https://bluenoc.io/
---
