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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server that lets an AI tool manage a ConnectMachine user's contacts, events, networks and digital cards through conversation (the docs list 40 tools across contacts, events, networks, digit
  name: ConnectMachine MCP Server
  slug: connectmachine-mcp-server
- description: Outbound webhooks that send a JSON POST to a user's HTTPS endpoint on contacts.created, contacts.updated and contacts.deleted, with X-ConnectMachine-Event and X-ConnectMachine-Delivery-ID headers, a 1
  name: ConnectMachine Webhooks
  slug: connectmachine-webhooks
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/connectmachine-ai/plans/connectmachine-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/connectmachine-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/connectmachine-ai/changelog/connectmachine-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/connectmachine-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/connectmachine-ai/conventions/connectmachine-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/connectmachine-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/connectmachine-ai/authentication/connectmachine-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connectmachine-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/connectmachine-ai/scopes/connectmachine-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/connectmachine-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/connectmachine-ai/lifecycle/connectmachine-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/connectmachine-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/connectmachine-ai/lifecycle/connectmachine-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connectmachine-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/connectmachine-ai/llms/connectmachine-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectmachine-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectmachine-ai/mcp/connectmachine-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connectmachine-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/connectmachine-ai/well-known/connectmachine-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connectmachine-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/connectmachine-ai/hosts/connectmachine-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connectmachine-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/connectmachine-ai/integrations/connectmachine-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/connectmachine-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/connectmachine-ai/vendors/connectmachine-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connectmachine-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/connectmachine-ai/security/connectmachine-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectmachine-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectmachine.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connectmachine.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.connectmachine.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connectmachine.ai/docs/overview
- group: company
  title: ''
  type: Blog
  url: https://www.connectmachine.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.connectmachine.ai/release-notes/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.connectmachine.ai/road-map/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.connectmachine.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.connectmachine.ai/help/
- group: operate
  title: ''
  type: Contact
  url: https://www.connectmachine.ai/contact-us/
- group: company
  title: ''
  type: About
  url: https://www.connectmachine.ai/about/
- group: start
  title: ''
  type: Login
  url: https://app.connectmachine.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectmachine.ai/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectmachine.ai/legal/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.connectmachine.ai/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/connectmachine/
- group: other
  title: ''
  type: X
  url: https://x.com/ConnectMachine
- group: commercial
  href: https://artifacts.apis.io/connectmachine-ai/terms/connectmachine-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connectmachine-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connectmachine-ai/privacy/connectmachine-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectmachine-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connectmachine-ai/eligibility/connectmachine-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connectmachine-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/connectmachine-ai/ai-preferences/connectmachine-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/connectmachine-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/connectmachine-ai/data-license/connectmachine-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connectmachine-ai-data-license.yml
created: '2026-11-04'
description: ConnectMachine (Connect Machine Inc., San Francisco, California) is an AI agent for private digital business cards and contact management. People share digital cards (the recipient needs no app), scan paper business cards, capture notes with an AI Concierge and AI Notetaker, and query their network in natural language. Apps run on iPhone, Android and the web (app.connectmachine.ai); CRM sync runs through Zapier, Make, n8n, Pabbly or webhooks, and AI tools can connect through a remote MCP server. Plans include Free, Individual and Team tiers.
image: https://www.connectmachine.ai/images/logo.svg
layout: provider
mcp_servers:
- description: Official remote MCP server from ConnectMachine that lets an AI tool manage a user's contacts, events, networks and digital cards through conversation. The provider documents 40 tools in six categories
  name: ConnectMachine MCP Server
  slug: connectmachine-mcp-server
modified: '2026-11-04'
name: ConnectMachine
nav: Providers
network: true
overview: 'ConnectMachine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Business Cards, Contact Management, Business Card Scanner, and Networking.


  ConnectMachine''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: ConnectMachine Plans Pricing
  plan_count: 3
  slug: connectmachine-ai-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: ConnectMachine Rate Limits
  slug: connectmachine-ai-rate-limits
scopes:
- name: ConnectMachine Scopes
  scope_count: 4
  slug: connectmachine-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConnectMachine Authentication
  slug: connectmachine-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ConnectMachine Domain Security
  slug: connectmachine-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: connectmachine-ai
tags:
- Company
- Digital Business Cards
- Contact Management
- Business Card Scanner
- Networking
- Artificial Intelligence
- MCP
- CRM
website: https://www.connectmachine.ai/
---
