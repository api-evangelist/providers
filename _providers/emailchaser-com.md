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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Emailchaser platform
  name: Emailchaser API
  slug: emailchaser-api
artifact_total: 8
asyncapis:
- description: ''
  name: Emailchaser Com Webhooks
  slug: emailchaser-com-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/emailchaser-com/rate-limits/emailchaser-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/emailchaser-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/emailchaser-com/plans/emailchaser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emailchaser-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emailchaser-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/emailchaser-com/asyncapi/emailchaser-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emailchaser-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/emailchaser-com/conventions/emailchaser-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/emailchaser-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/emailchaser-com/conventions/emailchaser-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/emailchaser-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.emailchaser.com/security-policy
- group: auth
  href: https://artifacts.apis.io/emailchaser-com/authentication/emailchaser-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emailchaser-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emailchaser-com/conformance/emailchaser-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emailchaser-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emailchaser-com/llms/emailchaser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emailchaser-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/emailchaser-com/mcp/emailchaser-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emailchaser-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/emailchaser-com/well-known/emailchaser-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailchaser-com-security.txt
- group: auth
  href: https://artifacts.apis.io/emailchaser-com/well-known/emailchaser-com-emailchaser-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/emailchaser-com-emailchaser-security.txt
- group: agent
  href: https://artifacts.apis.io/emailchaser-com/well-known/emailchaser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emailchaser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emailchaser-com/hosts/emailchaser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emailchaser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emailchaser-com/vendors/emailchaser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emailchaser-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emailchaser.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.emailchaser.com/help
- group: start
  title: ''
  type: SignUp
  url: https://app.emailchaser.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emailchaser.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emailchaser.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.emailchaser.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Emailchaser
- group: start
  title: ''
  type: GettingStarted
  url: https://www.emailchaser.com/docs/getting-started/start-here
- group: docs
  title: ''
  type: Documentation
  url: https://dev.emailchaser.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.emailchaser.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/emailchaser-com/security/emailchaser-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/emailchaser-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/emailchaser-com/security/emailchaser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emailchaser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emailchaser.com/
created: '2026-11-06'
description: Emailchaser provides an all-in-one cold email software platform that helps users find and verify leads, connect unlimited inboxes, and automate follow‑ups for a flat monthly rate. The service includes lead generation, email verification, multi‑inbox management, and sequence automation, targeting sales and marketing teams looking to scale outreach efficiently.
image: https://www.emailchaser.com/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.emailchaser.com requiring an API key.
  name: Emailchaser MCP Server
  slug: emailchaser-com-mcp-yml
modified: '2026-11-06'
name: Emailchaser
nav: Providers
network: true
overview: 'Emailchaser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cold Email, Sales, Marketing, Lead Generation, and Software-as-a-Service.


  The Emailchaser catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Emailchaser''s developer surface includes authentication, support, signup flow, pricing, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Emailchaser Plans Pricing
  plan_count: 5
  slug: emailchaser-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 10
  name: Emailchaser Rate Limits
  slug: emailchaser-com-rate-limits
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 47.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 50.5
    discoverability: 86.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.3
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emailchaser Authentication
  slug: emailchaser-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emailchaser Domain Security
  slug: emailchaser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Emailchaser Vulnerability Disclosure
  slug: emailchaser-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: emailchaser-com
tags:
- Cold Email
- Sales
- Marketing
- Lead Generation
- Software-as-a-Service
website: https://www.emailchaser.com/
---
