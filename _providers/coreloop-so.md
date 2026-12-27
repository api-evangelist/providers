---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'One Streamable HTTP MCP endpoint for the whole CoreLoop network, serving seven tools: search_businesses finds a business in the CoreLoop directory, and get_business_info, get_business_services, compar'
  name: CoreLoop Network MCP Router
  slug: coreloop-network-mcp
- description: The CoreLoop network over the Agent-to-Agent (A2A) protocol, with three skills (find_business, compare_business_services, route_business_task) so an agent can find a business and then query it without
  name: CoreLoop Network A2A Endpoint
  slug: coreloop-network-a2a
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/coreloop-so/rate-limits/coreloop-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coreloop-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coreloop-so/plans/coreloop-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coreloop-so-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coreloop-so/changelog/coreloop-so-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coreloop-so-changelog.yml
- group: design
  href: https://artifacts.apis.io/coreloop-so/conventions/coreloop-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coreloop-so-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://coreloop.so/trust
- group: auth
  href: https://artifacts.apis.io/coreloop-so/authentication/coreloop-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coreloop-so-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coreloop-so/lifecycle/coreloop-so-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coreloop-so-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coreloop-so/lifecycle/coreloop-so-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coreloop-so-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coreloop-so/conformance/coreloop-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coreloop-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coreloop-so/llms/coreloop-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coreloop-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/coreloop-so/mcp/coreloop-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coreloop-so-mcp.yml
- group: other
  href: https://artifacts.apis.io/coreloop-so/hosts/coreloop-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coreloop-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/coreloop-so/vendors/coreloop-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coreloop-so-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://coreloop.so/use-cases/support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coreloop.so/use-cases/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://coreloop.so/docs/publish-your-profile
- group: auth
  href: https://artifacts.apis.io/coreloop-so/security/coreloop-so-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coreloop-so-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coreloop-so/security/coreloop-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coreloop-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coreloop.so/
- group: docs
  title: ''
  type: Documentation
  url: https://coreloop.so/docs
- group: company
  title: ''
  type: Blog
  url: https://coreloop.so/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://coreloop.so/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://coreloop.so/pricing
- group: start
  title: ''
  type: SignUp
  url: https://coreloop.so/sign-up
- group: start
  title: ''
  type: Login
  url: https://coreloop.so/sign-in
- group: operate
  title: ''
  type: StatusPage
  url: https://coreloop.so/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coreloop.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coreloop.so/privacy
- group: commercial
  href: https://artifacts.apis.io/coreloop-so/terms/coreloop-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coreloop-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coreloop-so/privacy/coreloop-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coreloop-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coreloop-so/eligibility/coreloop-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coreloop-so-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coreloop-so/ai-preferences/coreloop-so-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coreloop-so-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coreloop-so/data-license/coreloop-so-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coreloop-so-data-license.yml
created: '2026-11-04'
description: 'CoreLoop is a platform that makes businesses ready for AI agents: it turns a company''s website into one shareable public page that AI assistants can find, understand and act on, and publishes the agent-facing interfaces for it, including a per-business llms.txt and, depending on configuration, per-business MCP and A2A endpoints, plus WebMCP support. A network-wide MCP router and A2A endpoint let agents search the CoreLoop business directory and then query services, availability or send inquiries to a listed business. Free to start.'
examples:
- key_count: 3
  name: CoreLoop Mcp Tools List
  slug: coreloop-so-mcp-tools-list
image: https://coreloop.so/opengraph-image.jpg?v=1
layout: provider
mcp_servers:
- description: Official remote CoreLoop network MCP server (MCP Registry listing so.coreloop/directory). search_businesses finds a business in the CoreLoop directory; the other tools query or contact it by business_
  name: CoreLoop Network MCP Router
  slug: coreloop-network-mcp-router
modified: '2026-11-04'
name: CoreLoop
nav: Providers
network: true
overview: 'CoreLoop is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, A2A, and llms.txt.


  CoreLoop''s developer surface includes changelog, authentication, support, getting-started guide, documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: CoreLoop Plans Pricing
  plan_count: 5
  slug: coreloop-so-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 8
  name: CoreLoop Rate Limits
  slug: coreloop-so-rate-limits
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 43.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoreLoop Authentication
  slug: coreloop-so-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoreLoop Domain Security
  slug: coreloop-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: CoreLoop Trust Center
  slug: coreloop-so-trust-center
  summary_line: trust center published
slug: coreloop-so
tags:
- Company
- AI Agents
- MCP
- A2A
- llms.txt
- Business Directory
- Agent Discoverability
website: https://coreloop.so/
---
