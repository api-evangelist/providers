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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP at https://mcp.convradar.com/mcp) that connects Google Analytics 4 to Claude, ChatGPT and other MCP clients and exposes read-only GA4 analytics, diagnostic, h
  name: ConvRadar MCP Server
  slug: convradar-mcp-server
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/convradar-com/integrations/convradar-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convradar-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/convradar-com/rate-limits/convradar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convradar-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convradar-com/plans/convradar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convradar-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/convradar-com/changelog/convradar-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/convradar-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/convradar-com/conventions/convradar-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convradar-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convradar-com/authentication/convradar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convradar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convradar-com/scopes/convradar-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/convradar-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/convradar-com/lifecycle/convradar-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convradar-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/convradar-com/conformance/convradar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convradar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convradar-com/llms/convradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convradar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/convradar-com/mcp/convradar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convradar-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/convradar-com/well-known/convradar-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/convradar-com-security.txt
- group: agent
  href: https://artifacts.apis.io/convradar-com/well-known/convradar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convradar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/convradar-com/hosts/convradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/convradar-com/vendors/convradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convradar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convradar-com/security/convradar-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/convradar-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convradar-com/security/convradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://convradar.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://convradar.com/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://convradar.com/guide
- group: operate
  title: ''
  type: Support
  url: https://convradar.com/contacts
- group: company
  title: ''
  type: Blog
  url: https://convradar.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://convradar.com/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://convradar.com/roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://convradar.com/status
- group: auth
  title: ''
  type: Security
  url: https://convradar.com/security
- group: start
  title: ''
  type: SignUp
  url: https://convradar.com/connect?intent=conversion
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convradar.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convradar.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://convradar.com/llms.txt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Pikaivan/convradar-mcp
- group: commercial
  href: https://artifacts.apis.io/convradar-com/terms/convradar-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convradar-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convradar-com/privacy/convradar-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convradar-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convradar-com/eligibility/convradar-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convradar-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convradar-com/ai-preferences/convradar-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convradar-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convradar-com/data-license/convradar-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convradar-com-data-license.yml
created: '2026-11-04'
description: Conversion Radar (ConvRadar, convradar.com, operated by Ivan Pika) is a hosted MCP server that connects Google Analytics 4 to Claude and ChatGPT. It runs automated conversion audits on GA4 data -- funnel leak diagnosis, anomaly detection, segment comparison, traffic mix and paid geography analysis -- and returns exact numbers with prioritised fixes. It also publishes sourced conversion and add-to-cart rate benchmarks by industry, device and region. Claude users add https://mcp.convradar.com/mcp as a custom connector (OAuth 2.1); ChatGPT users install it as an official plugin.
image: https://convradar.com/opengraph-image?58cde26ee4a525a1
layout: provider
mcp_servers:
- description: Connect your GA4 and ask in plain English — ConvRadar finds what's leaking money in your funnel, tells you the fix, and keeps checking the week after.
  name: ConvRadar MCP Server
  slug: convradar
modified: '2026-11-04'
name: Conversion Radar
nav: Providers
network: true
overview: 'Conversion Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Google Analytics 4, MCP, and Conversion Rate Optimization.


  Conversion Radar''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: Conversion Radar Plans Pricing
  plan_count: 4
  slug: convradar-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Conversion Radar Rate Limits
  slug: convradar-com-rate-limits
scopes:
- name: Conversion Radar Scopes
  scope_count: 2
  slug: convradar-com-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 45.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.98
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Conversion Radar Authentication
  slug: convradar-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Conversion Radar Domain Security
  slug: convradar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Conversion Radar Vulnerability Disclosure
  slug: convradar-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: convradar-com
tags:
- Company
- Analytics
- Google Analytics 4
- MCP
- Conversion Rate Optimization
- E-Commerce
- Benchmarks
- AI Agents
website: https://convradar.com/
---
