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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://clavem.io
  baseurl_source: declared
  description: 'The Clavem API: a License API (activate, validate, deactivate, heartbeat, borrow, trial start) that apps call with the license key as the credential, a management API under /v1/admin authenticated wit'
  name: Clavem API
  slug: clavem-io-api
- description: Remote Model Context Protocol server at https://clavem.io/mcp that exposes the management API to AI assistants as tools for products, licenses, named seats, trials, Stripe and other payment links, rel
  name: Clavem MCP Server
  slug: clavem-io-mcp
artifact_total: 21
asyncapis:
- description: ''
  name: Clavem Io Webhooks
  slug: clavem-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/clavem-io/rate-limits/clavem-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clavem-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clavem-io/plans/clavem-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clavem-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/rules/clavem-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clavem-io-rules.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/json-ld/clavem-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clavem-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clavem-io/vocabulary/clavem-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clavem-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clavem-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/asyncapi/clavem-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clavem-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/data-model/clavem-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clavem-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clavem-io/changelog/clavem-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clavem-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/conventions/clavem-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clavem-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/clavem-io/sandbox/clavem-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clavem-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/clavem-io/authentication/clavem-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clavem-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clavem-io/scopes/clavem-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clavem-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/lifecycle/clavem-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clavem-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/errors/clavem-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clavem-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clavem-io/conformance/clavem-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clavem-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clavem-io/llms/clavem-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clavem-io-llms.txt
- group: build
  href: https://artifacts.apis.io/clavem-io/mcp/clavem-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/clavem-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clavem-io/mcp/clavem-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clavem-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/clavem-io/well-known/clavem-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clavem-io-security.txt
- group: auth
  href: https://artifacts.apis.io/clavem-io/well-known/clavem-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clavem-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/clavem-io/well-known/clavem-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clavem-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clavem-io/hosts/clavem-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clavem-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clavem-io/integrations/clavem-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clavem-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clavem-io/vendors/clavem-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clavem-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/clavem-io/packages/clavem-io-packages.yml
  title: ''
  type: Packages
  url: packages/clavem-io-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://clavem.io/docs/webhooks
- group: auth
  title: ''
  type: Security
  url: https://clavem.io/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@clavem-io/sdk
- group: auth
  href: https://artifacts.apis.io/clavem-io/security/clavem-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clavem-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clavem-io/security/clavem-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clavem-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clavem.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clavem.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://clavem.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://clavem.io/docs
- group: company
  title: ''
  type: Blog
  url: https://clavem.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://clavem.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clavem-io
- group: commercial
  title: ''
  type: Pricing
  url: https://clavem.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://clavem.io/signup
- group: start
  title: ''
  type: Login
  url: https://clavem.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clavem.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clavem.io/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://clavem.io/contact
- group: other
  title: ''
  type: Subprocessors
  url: https://clavem.io/legal/privacy#processors
- group: other
  title: ''
  type: DataResidency
  url: https://clavem.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clavem.io/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://clavem.io/mcp
  - status: 401
    url: https://api.clavem.io/mcp
  - status: 200
    url: https://clavem.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Clavem is a license key and software distribution platform for independent software sellers: it issues Ed25519-signed license keys from sales on Stripe, Polar, Dodo Payments, Creem and Paddle, handles device activation, offline verification, floating and named seats, free trials, add-ons and auto-update feeds, and hosts release downloads. Developers integrate through an unauthenticated License API called from their apps, a bearer-key management API for their own backend, webhooks that follow Standard Webhooks, JavaScript and Swift SDKs, and a remote MCP server at clavem.io/mcp.'
image: https://clavem.io/og.png
json_schemas:
- name: GetV1AdminAccessResponse
  property_count: 9
  slug: clavem-io-get-v1-admin-access-response
- name: GetV1AdminBuyersExportResponse
  property_count: 8
  slug: clavem-io-get-v1-admin-buyers-export-response
- name: PostV1AdminBuyersEraseRequest
  property_count: 4
  slug: clavem-io-post-v1-admin-buyers-erase-request
- name: PostV1AdminWebhooksRequest
  property_count: 3
  slug: clavem-io-post-v1-admin-webhooks-request
- name: PostV1AdminWebhooksResponse
  property_count: 8
  slug: clavem-io-post-v1-admin-webhooks-response
- name: PostV1LicensesBorrowResponse
  property_count: 7
  slug: clavem-io-post-v1-licenses-borrow-response
jsonld:
- class_count: 43
  name: Clavem Io Context
  property_count: 69
  slug: clavem-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at clavem.io requiring OAuth; 70 tools listed.
  name: Clavem MCP server
  slug: clavem-mcp-server
modified: '2026-12-24'
name: Clavem
nav: Providers
network: true
overview: 'Clavem is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Licensing, License Keys, Payments, and Developer Tools.


  The Clavem catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Clavem''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: Clavem Plans Pricing
  plan_count: 5
  slug: clavem-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 6
  name: Clavem Rate Limits
  slug: clavem-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Clavem API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: clavem-io-rules
scopes:
- name: Clavem Scopes
  scope_count: 2
  slug: clavem-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.43
      facet: regulatory
      mean: 19.5
      score: 49.0
      weight: 0.15
    base: 55.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.54
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 49.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Clavem Authentication
  slug: clavem-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Clavem Domain Security
  slug: clavem-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Clavem Vulnerability Disclosure
  slug: clavem-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: clavem-io-activate-and-validate-license
  slug: clavem-io-activate-and-validate-license
  url: https://artifacts.apis.io/clavem-io/skills/clavem-io-activate-and-validate-license.md
- name: clavem-io-issue-and-manage-license
  slug: clavem-io-issue-and-manage-license
  url: https://artifacts.apis.io/clavem-io/skills/clavem-io-issue-and-manage-license.md
- name: clavem-io-test-purchase-in-sandbox
  slug: clavem-io-test-purchase-in-sandbox
  url: https://artifacts.apis.io/clavem-io/skills/clavem-io-test-purchase-in-sandbox.md
slug: clavem-io
tags:
- Company
- Software Licensing
- License Keys
- Payments
- Developer Tools
- MCP
- Software-as-a-Service
website: https://clavem.io/
---
