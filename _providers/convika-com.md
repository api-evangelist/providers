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
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1) that lets AI clients such as Claude, Claude Code and Codex save HTML as Convika pages, return private preview links and publish them; the docs describe i
  name: Convika MCP Server
  slug: convika-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/convika-com/rate-limits/convika-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convika-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convika-com/plans/convika-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convika-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conventions/convika-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/convika-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conventions/convika-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convika-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/authentication/convika-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convika-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/scopes/convika-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/convika-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/convika-com/conformance/convika-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convika-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convika-com/llms/convika-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convika-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/convika-com/mcp/convika-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convika-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/convika-com/well-known/convika-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convika-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/convika-com/hosts/convika-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convika-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/convika-com/integrations/convika-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convika-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convika-com/vendors/convika-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convika-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/convika-com/security/convika-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convika-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convika.com/
- group: docs
  title: ''
  type: Documentation
  url: https://convika.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://convika.com/blog/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://convika.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://convika.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://convika.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://app.convika.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.convika.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convika.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convika.com/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/convika_ai
- group: commercial
  href: https://artifacts.apis.io/convika-com/terms/convika-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convika-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convika-com/privacy/convika-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convika-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convika-com/eligibility/convika-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convika-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/convika-com/ai-preferences/convika-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/convika-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/convika-com/data-license/convika-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convika-com-data-license.yml
created: '2026-11-04'
description: Convika is a web publishing service that turns HTML files and landing pages made with AI tools such as ChatGPT, Claude, or Gemini into public links anyone can open on a phone, iPad, or Chromebook. Users upload an HTML file, generate a page with AI in the dashboard, or save pages directly from an MCP client like Claude, Claude Code, or Codex. Pages get a private preview, then publish to a convika.page URL or a custom domain, with visitor analytics and forms; Free and Pro ($12/month) plans are offered.
image: https://convika.com/og-card-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.convika.com over streamable HTTP requiring OAuth; 55 tools listed.
  name: Convika MCP Server
  slug: com-convika-convika
modified: '2026-11-04'
name: Convika
nav: Providers
network: true
overview: 'Convika is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Hosting, HTML Publishing, Landing Pages, and MCP.


  Convika''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, signup flow, and 23 more developer resources.'
plans:
- name: Convika Plans Pricing
  plan_count: 5
  slug: convika-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: Convika Rate Limits
  slug: convika-com-rate-limits
scopes:
- name: Convika Scopes
  scope_count: 2
  slug: convika-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Convika Authentication
  slug: convika-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Convika Domain Security
  slug: convika-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convika-com
tags:
- Company
- Web Hosting
- HTML Publishing
- Landing Pages
- MCP
- Artificial Intelligence
- Forms
- Analytics
website: https://convika.com/
---
