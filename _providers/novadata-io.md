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
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (Streamable HTTP) that gives AI assistants such as Claude, ChatGPT, Microsoft Copilot, Gemini and Grok access to a connected Amazon account in Nova: sales and profit, live orders, ad'
  name: Nova MCP Server
  slug: nova-mcp-server
- description: Read-only database access to an organization's own Nova data at share.novadata.io, reachable over the MySQL wire protocol, native ClickHouse and HTTPS with TLS, for BI tools such as Looker Studio, Pow
  name: Nova Data Share
  slug: nova-data-share
artifact_total: 10
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novadata
- group: operate
  href: https://artifacts.apis.io/novadata-io/rate-limits/novadata-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novadata-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novadata-io/plans/novadata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novadata-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novadata-io/changelog/novadata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/novadata-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/novadata-io/conventions/novadata-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/novadata-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/novadata-io/conventions/novadata-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/novadata-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://novadata.io/security
- group: auth
  title: ''
  type: Security
  url: https://novadata.io/security
- group: auth
  href: https://artifacts.apis.io/novadata-io/authentication/novadata-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novadata-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/novadata-io/scopes/novadata-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/novadata-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://novadata.io/docs/mcp/tools
- group: design
  href: https://artifacts.apis.io/novadata-io/lifecycle/novadata-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/novadata-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novadata-io/errors/novadata-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novadata-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/novadata-io/conformance/novadata-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novadata-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novadata-io/llms/novadata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novadata-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/novadata-io/mcp/novadata-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/novadata-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/novadata-io/well-known/novadata-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/novadata-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/novadata-io/well-known/novadata-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/novadata-io-security.txt
- group: agent
  href: https://artifacts.apis.io/novadata-io/well-known/novadata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novadata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/novadata-io/hosts/novadata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novadata-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/novadata-io/integrations/novadata-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/novadata-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novadata-io/vendors/novadata-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novadata-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/novadata-io/security/novadata-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/novadata-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/novadata-io/security/novadata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/novadata-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/novadata-io/security/novadata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novadata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://novadata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://novadata.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://novadata.io/docs/getting-started/how-nova-works
- group: docs
  title: ''
  type: APIReference
  url: https://novadata.io/docs/mcp/tools
- group: company
  title: ''
  type: Blog
  url: https://novadata.io/resources/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://novadata.io/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://novadata.io/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://novadata.io/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://app.novadata.io/signup?source=pricing_preview_free
- group: operate
  title: ''
  type: Support
  url: https://novadata.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novadata.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novadata.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://novadata.io/press
- group: other
  title: ''
  type: Subprocessors
  url: https://novadata.io/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://novadata.io/security
- group: other
  title: ''
  type: DataResidency
  url: https://novadata.io/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://novadata.io/privacy-policy
created: '2026-12-25'
description: Nova (Nova Data Analytics, a French SAS based in Dardilly near Lyon) is an Amazon analytics platform for sellers, vendors, agencies and brands, covering profit and loss per SKU, advertising and DSP reporting, inventory, listing health and Vendor Central. It exposes the same data to AI assistants through the Nova MCP server, a remote Model Context Protocol endpoint secured with OAuth that can read metrics and, after a human confirms a preview, edit listings, prices and cost settings, and to BI tools through Nova Data Share, read-only database access over MySQL and ClickHouse protocols.
image: https://novadata.io/nova-og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.novadata.io over streamable HTTP requiring OAuth; 56 tools listed.
  name: Nova MCP
  slug: nova-mcp
modified: '2026-12-25'
name: Nova
nav: Providers
network: true
overview: 'Nova is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, E-Commerce, Analytics, and MCP.


  Nova''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Nova Plans Pricing
  plan_count: 3
  slug: novadata-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Nova Rate Limits
  slug: novadata-io-rate-limits
scopes:
- name: Nova Scopes
  scope_count: 4
  slug: novadata-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.84
      facet: regulatory
      mean: 15.1
      score: 60.7
      weight: 0.15
    base: 44.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 86.7
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nova Authentication
  slug: novadata-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Nova Domain Security
  slug: novadata-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nova Vulnerability Disclosure
  slug: novadata-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nova Trust Center
  slug: novadata-io-trust-center
  summary_line: GDPR
slug: novadata-io
tags:
- Company
- Amazon
- E-Commerce
- Analytics
- MCP
- AI Agents
- Advertising
- Inventory
website: https://novadata.io/
---
