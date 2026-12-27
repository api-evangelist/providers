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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API (/api/v1) documented at otpbox.io/docs for creating disposable test inboxes and identities, waiting for and extracting one-time passcodes and verification/magic links from incoming mail, batc
  name: OTPBox API
  slug: otpbox-api
- description: Official remote MCP server advertised in otpbox.io/llms.txt and the developer docs, exposing OTPBox inbox and OTP tools to AI agents.
  name: OTPBox MCP Server
  slug: otpbox-mcp
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/otpbox-io/rate-limits/otpbox-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/otpbox-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/otpbox-io/plans/otpbox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/otpbox-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/otpbox-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/otpbox-io/changelog/otpbox-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/otpbox-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/otpbox-io/conventions/otpbox-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/otpbox-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/otpbox-io/conventions/otpbox-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/otpbox-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/otpbox-io/sandbox/otpbox-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/otpbox-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/otpbox-io/authentication/otpbox-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/otpbox-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/otpbox-io/scopes/otpbox-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/otpbox-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/otpbox-io/lifecycle/otpbox-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/otpbox-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/otpbox-io/errors/otpbox-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/otpbox-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/otpbox-io/conformance/otpbox-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/otpbox-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/otpbox-io/llms/otpbox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/otpbox-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/otpbox-io/mcp/otpbox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/otpbox-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/otpbox-io/hosts/otpbox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/otpbox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/otpbox-io/integrations/otpbox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/otpbox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/otpbox-io/vendors/otpbox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/otpbox-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/otpbox-io/packages/otpbox-io-packages.yml
  title: ''
  type: SDKs
  url: packages/otpbox-io-packages.yml
- group: build
  href: https://artifacts.apis.io/otpbox-io/packages/otpbox-io-packages.yml
  title: ''
  type: Packages
  url: packages/otpbox-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/otpbox-io/security/otpbox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otpbox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otpbox.io/
- group: docs
  title: ''
  type: APIReference
  url: https://otpbox.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://otpbox.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://otpbox.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://otpbox.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://otpbox.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otpbox.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otpbox.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://otpbox.io/llms.txt
created: '2026-12-25'
description: OTPBox (otpbox.io) is email infrastructure for AI testing agents and QA automation. Its REST API and official remote MCP server let agents and test suites create disposable test inboxes and identities, then wait for and extract one-time passcodes (OTPs) and verification or magic links from incoming mail, with webhooks and bulk inbox provisioning. The same service also runs a free consumer temporary-email site where inboxes expire after one hour. The developer API has a free tier and paid plans.
image: https://otpbox.io/og-image.png
layout: provider
mcp_servers:
- description: Real disposable email inboxes for AI testing agents and end-to-end tests. Create an inbox or a full test identity, sign up to your app with it, wait for the email, and read the OTP code or verificatio
  name: OTPBox MCP Server
  slug: otpbox
modified: '2026-12-25'
name: OTPBox
nav: Providers
network: true
overview: 'OTPBox is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Temporary Email, OTP, and Testing.


  OTPBox''s developer surface includes changelog, sandbox, authentication, API reference, documentation, pricing, and 23 more developer resources.'
plans:
- name: OTPBox Plans Pricing
  plan_count: 5
  slug: otpbox-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: OTPBox Rate Limits
  slug: otpbox-io-rate-limits
scopes:
- name: OTPBox Scopes
  scope_count: 8
  slug: otpbox-io-scopes
  summary_line: 8 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.19
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OTPBox Authentication
  slug: otpbox-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OTPBox Domain Security
  slug: otpbox-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: otpbox
  slug: otpbox-io-otpbox
  url: https://artifacts.apis.io/otpbox-io/skills/otpbox-io-otpbox.md
slug: otpbox-io
tags:
- Company
- Email
- Temporary Email
- OTP
- Testing
- AI Agents
- MCP
- QA Automation
website: https://otpbox.io/
---
