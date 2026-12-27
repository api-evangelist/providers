---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that lets a business connect an AI app such as Claude, ChatGPT or Grok to its Purple Cow account to search creators and open campaigns, look up and quote prices, re
  name: Purple Cow MCP Connector
  slug: purple-cow-mcp-connector
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/pcow-io/well-known/pcow-io-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pcow-io-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/pcow-io/well-known/pcow-io-api-intercom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pcow-io-api-intercom-help-security.txt
- group: operate
  href: https://artifacts.apis.io/pcow-io/rate-limits/pcow-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pcow-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pcow-io/plans/pcow-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pcow-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pcow-io/conventions/pcow-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pcow-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://app.pcow.io/security
- group: auth
  href: https://artifacts.apis.io/pcow-io/authentication/pcow-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pcow-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pcow-io/scopes/pcow-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pcow-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pcow-io/errors/pcow-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pcow-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/pcow-io/llms/pcow-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pcow-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pcow-io/mcp/pcow-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pcow-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pcow-io/well-known/pcow-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pcow-io-security.txt
- group: auth
  href: https://artifacts.apis.io/pcow-io/well-known/pcow-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pcow-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pcow-io/well-known/pcow-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pcow-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pcow-io/hosts/pcow-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pcow-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pcow-io/integrations/pcow-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pcow-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pcow-io/vendors/pcow-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pcow-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pcow-io/security/pcow-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pcow-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pcow-io/security/pcow-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pcow-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pcow.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.pcow.io/docs/developers
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/lumos-tech-fzco/en/
- group: operate
  title: ''
  type: Support
  url: https://app.pcow.io/help-center
- group: company
  title: ''
  type: Blog
  url: https://pcow.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://pcow.io/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://pcow.io/how-it-works/
- group: start
  title: ''
  type: SignUp
  url: https://app.pcow.io/signup?role=BUSINESS
- group: start
  title: ''
  type: Login
  url: https://app.pcow.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pcow.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pcow.io/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://app.pcow.io/contact-us
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pcow.io/privacy-policy/
- group: other
  title: ''
  type: Subprocessors
  url: https://pcow.io/privacy-policy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://pcow.io/llms.txt
created: '2026-12-25'
description: Purple Cow is a creator marketing platform operated by Lumos Tech - FZCO (Dubai, UAE) that connects businesses with vetted UGC creators and micro and nano influencers across Arabic-speaking markets, running briefs, creator matching, drafts, frame-by-frame review, revisions and escrowed payment in one workflow. Its programmatic surface is a remote MCP connector for AI apps (OAuth 2.1) that reads campaigns, creators, prices and wallet summaries and saves campaign drafts; it states it offers no public REST API, SDKs or webhooks.
image: https://pcow.io/wp-content/themes/purplecow-marketing/assets/img/purple-cow-og-1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pcow.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: Purple Cow MCP Server
  slug: io-pcow-purple-cow
modified: '2026-12-25'
name: Purple Cow
nav: Providers
network: true
overview: 'Purple Cow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Marketing, UGC, Influencer Marketing, and Marketplace.


  Purple Cow''s developer surface includes authentication, documentation, support, engineering blog, pricing, getting-started guide, signup flow, and 27 more developer resources.'
plans:
- name: Purple Cow Plans Pricing
  plan_count: 2
  slug: pcow-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Purple Cow Rate Limits
  slug: pcow-io-rate-limits
scopes:
- name: Purple Cow Scopes
  scope_count: 6
  slug: pcow-io-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.52
      facet: regulatory
      mean: 15.1
      score: 45.2
      weight: 0.15
    base: 31.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Purple Cow Authentication
  slug: pcow-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Purple Cow Domain Security
  slug: pcow-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Purple Cow Vulnerability Disclosure
  slug: pcow-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pcow-io
tags:
- Company
- Creator Marketing
- UGC
- Influencer Marketing
- Marketplace
- MCP
- Video
- Middle East
website: https://pcow.io/
---
