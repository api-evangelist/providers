---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Overskill Agentic Access
  operation_count: 1
  slug: overskill-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Payable operations API for Overskill agents
  name: Overskill API
  slug: overskill-api
artifact_total: 11
asyncapis:
- description: ''
  name: Overskill Com Webhooks
  slug: overskill-com-webhooks
common:
- group: auth
  title: ''
  type: Security
  url: https://www.overskill.com/security
- group: agent
  href: https://artifacts.apis.io/overskill-com/agentic-access/overskill-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overskill-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/overskill-com/rate-limits/overskill-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overskill-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overskill-com/plans/overskill-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overskill-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/overskill-com/rules/overskill-com-rules.yml
  title: ''
  type: Spectral
  url: rules/overskill-com-rules.yml
- group: design
  href: https://artifacts.apis.io/overskill-com/asyncapi/overskill-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/overskill-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/overskill-com/changelog/overskill-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/overskill-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.overskill.com/trust
- group: auth
  href: https://artifacts.apis.io/overskill-com/authentication/overskill-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overskill-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/overskill-com/errors/overskill-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overskill-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overskill-com/conformance/overskill-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overskill-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/overskill-com/a2a/overskill-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/overskill-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/overskill-com/mcp/overskill-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/overskill-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/overskill-com/well-known/overskill-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overskill-com-security.txt
- group: auth
  href: https://artifacts.apis.io/overskill-com/well-known/overskill-com-overskill-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overskill-com-overskill-security.txt
- group: agent
  href: https://artifacts.apis.io/overskill-com/well-known/overskill-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overskill-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/overskill-com/hosts/overskill-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overskill-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/overskill-com/vendors/overskill-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/overskill-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overskill.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.overskill.com/help/categories
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overskill.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.overskill.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OverskillDev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.overskill.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.overskill.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.overskill.com/help/articles/getting-started-with-the-overskill-partner-api
- group: docs
  title: ''
  type: Documentation
  url: https://dev.overskill.com/
- group: auth
  href: https://artifacts.apis.io/overskill-com/security/overskill-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/overskill-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/overskill-com/security/overskill-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/overskill-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/overskill-com/security/overskill-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overskill-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overskill.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://overskill.com/openapi.json
  - status: null
    url: https://www.overskill.com/openapi.json
  - status: 401
    url: https://www.overskill.com/mcp
  - status: 200
    url: https://overskill.com/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Overskill provides a platform that lets founders, creators, and small teams turn ideas into functional web applications without needing to hire engineers. Using AI agents, templates, and integrations, users can build, test, and publish apps, customize workflows, and manage deployments. The service offers various pricing plans, a developer portal, and extensive documentation covering getting started, integrations, and security.
image: https://assets.overskill.com/og/home-v1.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.overskill.com.
  name: Overskill MCP Server
  slug: overskill-com-mcp-yml
modified: '2026-11-20'
name: Overskill
nav: Providers
network: true
overview: 'Overskill is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Artificial Intelligence, No-Code, Web App, and Startups.


  The Overskill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Overskill''s developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: Overskill Plans Pricing
  plan_count: 4
  slug: overskill-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Overskill Rate Limits
  slug: overskill-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Overskill API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: overskill-com-rules
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 78.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Overskill Authentication
  slug: overskill-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Overskill Domain Security
  slug: overskill-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Overskill Vulnerability Disclosure
  slug: overskill-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Overskill Trust Center
  slug: overskill-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: overskill-com
tags:
- Platform
- Artificial Intelligence
- No-Code
- Web App
- Startups
website: https://www.overskill.com/
---
