---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that connects Claude, Cursor, ChatGPT, VS Code and other MCP clients to a Cloziq workspace to create offers, launch and test Instagram DM sales agents, and read fu
  name: Cloziq MCP Server
  slug: cloziq-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cloziq-com/conventions/cloziq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloziq-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloziq-com/authentication/cloziq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloziq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloziq-com/scopes/cloziq-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloziq-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cloziq-com/llms/cloziq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloziq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloziq-com/mcp/cloziq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloziq-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cloziq-com/well-known/cloziq-com-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloziq-com-partners-security.txt
- group: agent
  href: https://artifacts.apis.io/cloziq-com/well-known/cloziq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloziq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloziq-com/hosts/cloziq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloziq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloziq-com/integrations/cloziq-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloziq-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloziq-com/vendors/cloziq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloziq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloziq-com/security/cloziq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloziq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloziq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloziq.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cloziq.com/hc/cloziq/en/categories/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.cloziq.com/
- group: company
  title: ''
  type: Blog
  url: https://cloziq.com/resources/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.cloziq.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.cloziq.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloziq.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloziq.com/legal/privacy
- group: operate
  title: ''
  type: Contact
  url: https://cloziq.com/contact
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cloziq.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cloziq-com/terms/cloziq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloziq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloziq-com/privacy/cloziq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloziq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloziq-com/eligibility/cloziq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloziq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloziq-com/ai-preferences/cloziq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloziq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloziq-com/data-license/cloziq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloziq-com-data-license.yml
created: '2026-11-04'
description: Cloziq (cloziq.com) is an AI sales agent and business DM inbox for people who sell in the DMs. Its agents answer Instagram comments, story replies and DMs and click-to-Messenger ad leads, qualify prospects on the seller's rules, handle objections, book calls in-thread (via Calendly or conversational booking), send Stripe checkout links and escalate to a human when needed. It targets high-ticket sellers such as fitness coaches, creators, consultants and agencies, and publishes a remote MCP server (https://mcp.cloziq.com/mcp, OAuth sign-in) that lets Claude, Cursor, ChatGPT and other MCP clients create offers, launch and test agents, and read results.
image: https://cloziq.com/api/og?title=Cloziq%3A+The+Business+DM+Inbox+for+People+Who+Sell+in+the+DMs
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cloziq.com over streamable HTTP requiring OAuth; 25 tools listed.
  name: Cloziq MCP Server
  slug: cloziq-mcp-server
modified: '2026-11-04'
name: Cloziq
nav: Providers
network: true
overview: 'Cloziq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Sales Agent, Instagram, Facebook Messenger, and Direct Messaging.


  Cloziq''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Cloziq Plans Pricing
  plan_count: 0
  slug: cloziq-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Cloziq Rate Limits
  slug: cloziq-com-rate-limits
scopes:
- name: Cloziq Scopes
  scope_count: 4
  slug: cloziq-com-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cloziq Authentication
  slug: cloziq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cloziq Domain Security
  slug: cloziq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloziq-com
tags:
- Company
- AI Sales Agent
- Instagram
- Facebook Messenger
- Direct Messaging
- Appointment-Setting
- Sales Automation
- MCP
website: https://cloziq.com/
---
