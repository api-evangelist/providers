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
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Qelka Agentic Access
  operation_count: 39
  slug: qelka-com-agentic-access
  summary_line: 39 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qelka.com/v1
  baseurl_source: declared
  description: REST API for validating phone numbers, verifying email addresses, analyzing IP addresses and checking business, finance, vehicle and public-records identifiers, plus bulk CSV jobs and account informat
  name: Qelka API
  slug: qelka-api
- description: Hosted remote MCP server exposing the Qelka checks as tools to Claude, Cursor, VS Code and other MCP clients, authenticated with a Qelka API key in the Authorization header.
  name: Qelka MCP Server
  slug: qelka-mcp-server
artifact_total: 19
asyncapis:
- description: ''
  name: Qelka Com Webhooks
  slug: qelka-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/qelka-com/agentic-access/qelka-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qelka-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/qelka-com/rate-limits/qelka-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qelka-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qelka-com/plans/qelka-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qelka-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/rules/qelka-com-rules.yml
  title: ''
  type: Spectral
  url: rules/qelka-com-rules.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/json-ld/qelka-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qelka-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/qelka-com/vocabulary/qelka-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qelka-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qelka-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/asyncapi/qelka-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qelka-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/data-model/qelka-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qelka-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/qelka-com/changelog/qelka-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/qelka-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/conventions/qelka-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qelka-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/qelka-com/sandbox/qelka-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/qelka-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/lifecycle/qelka-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qelka-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/errors/qelka-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qelka-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qelka-com/conformance/qelka-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qelka-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qelka-com/llms/qelka-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qelka-com-llms.txt
- group: build
  href: https://artifacts.apis.io/qelka-com/mcp/qelka-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/qelka-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/qelka-com/mcp/qelka-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qelka-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/qelka-com/hosts/qelka-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qelka-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qelka-com/vendors/qelka-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qelka-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/qelka-com/packages/qelka-com-packages.yml
  title: ''
  type: SDKs
  url: packages/qelka-com-packages.yml
- group: build
  href: https://artifacts.apis.io/qelka-com/packages/qelka-com-packages.yml
  title: ''
  type: Packages
  url: packages/qelka-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/qelka-com/authentication/qelka-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qelka-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qelka-com/security/qelka-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qelka-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qelka.com
- group: docs
  title: ''
  type: Documentation
  url: https://qelka.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://qelka.com/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://qelka.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://qelka.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://qelka.com/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://qelka.com/login
- group: start
  title: ''
  type: SignUp
  url: https://qelka.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://qelka.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qelka.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qelka.com/terms
- group: operate
  title: ''
  type: Support
  url: https://qelka.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://qelka.com/status
- group: auth
  title: ''
  type: Security
  url: https://qelka.com/security
- group: design
  title: ''
  type: Webhooks
  url: https://qelka.com/docs/webhooks
- group: agent
  title: ''
  type: LLMsTxt
  url: https://qelka.com/llms.txt
created: '2026-11-27'
description: Qelka is a data-validation and enrichment API operated by Qore Games SAS (Paris). One API key and one credit balance cover phone validation, carrier and line-type lookup, email verification, IP geolocation and VPN detection, IBAN, EU VAT, LEI and VIN checks, sanctions and OIG screening, domain, website and company intelligence, and public-records lookups, with bulk CSV jobs, signed webhooks, a test mode, a JavaScript SDK and a hosted MCP server.
image: https://qelka.com/favicon.ico
json_schemas:
- name: BatchRequest
  property_count: 1
  slug: qelka-com-batch-request
- name: CompanyResult
  property_count: 29
  slug: qelka-com-company-result
- name: EmailAuthResult
  property_count: 17
  slug: qelka-com-email-auth-result
- name: SecCompanyResult
  property_count: 12
  slug: qelka-com-sec-company-result
- name: SignupCheckResult
  property_count: 14
  slug: qelka-com-signup-check-result
- name: UrlResult
  property_count: 28
  slug: qelka-com-url-result
jsonld:
- class_count: 74
  name: Qelka Com Context
  property_count: 273
  slug: qelka-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.qelka.com over streamable HTTP requiring an API key; 35 tools listed.
  name: Qelka MCP Server
  slug: qelka-mcp-server
modified: '2026-11-27'
name: Qelka
nav: Providers
network: true
overview: 'Qelka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Phone Validation, Email Verification, IP Geolocation, and Data Enrichment.


  The Qelka catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Qelka''s developer surface includes changelog, sandbox, authentication, documentation, API reference, engineering blog, getting-started guide, and 33 more developer resources.'
plans:
- name: Qelka Plans Pricing
  plan_count: 8
  slug: qelka-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Qelka Rate Limits
  slug: qelka-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Qelka API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 12
  slug: qelka-com-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.59
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 85.9
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Qelka Authentication
  slug: qelka-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qelka Domain Security
  slug: qelka-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: qelka-bulk-clean-list
  slug: qelka-com-bulk-clean-list
  url: https://artifacts.apis.io/qelka-com/skills/qelka-com-bulk-clean-list.md
- name: qelka-validate-signup
  slug: qelka-com-validate-signup
  url: https://artifacts.apis.io/qelka-com/skills/qelka-com-validate-signup.md
slug: qelka-com
tags:
- Company
- Phone Validation
- Email Verification
- IP Geolocation
- Data Enrichment
- Fraud Prevention
- Sanctions Screening
- MCP
website: https://qelka.com
---
