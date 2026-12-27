---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server (streamable HTTP, OAuth) for buyers in the Appcart Professional Buyers Program: search and filter anonymous app listings, set alerts, read agreements, request access (signing the NDA'
  name: Appcart for buyers MCP server
  slug: appcart-for-buyers-mcp
- description: 'Remote MCP server (streamable HTTP, OAuth) for app sellers and their teams: add apps, check setup status, edit the listing and deal terms, read the verified P&L, revenue metrics and ad performance, la'
  name: Appcart for sellers MCP server
  slug: appcart-for-sellers-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/appcart-ai/plans/appcart-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appcart-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appcart-ai/changelog/appcart-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appcart-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/appcart-ai/conventions/appcart-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appcart-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/appcart-ai/authentication/appcart-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appcart-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appcart-ai/scopes/appcart-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appcart-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/appcart-ai/lifecycle/appcart-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appcart-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/appcart-ai/llms/appcart-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appcart-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/appcart-ai/well-known/appcart-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appcart-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/appcart-ai/hosts/appcart-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/appcart-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/appcart-ai/integrations/appcart-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/appcart-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appcart-ai/vendors/appcart-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/appcart-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/appcart-ai/security/appcart-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appcart-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appcart.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://appcart.ai/docs/ai
- group: commercial
  title: ''
  type: Pricing
  url: https://appcart.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appcart.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appcart.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://appcart.ai/support
- group: start
  title: ''
  type: Portal
  url: https://buy.appcart.ai
- group: start
  title: ''
  type: Portal
  url: https://sell.appcart.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appcart-ai
- group: other
  title: ''
  type: X
  url: https://x.com/appcart_ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@appcart_ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appcart.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://appcart.ai/privacy
created: '2026-12-24'
description: Appcart (appcart.ai) is a private marketplace for buying and selling iOS and Android apps. Sellers connect App Store Connect or Google Play, billing tools, ad accounts and bank feeds with read-only access, and Appcart builds a verified profit and loss and an anonymous listing; verified buyers sign an NDA to request access. Appcart publishes two OAuth-protected remote MCP servers, Appcart for buyers and Appcart for sellers, listed in the official MCP registry, so AI apps such as Claude, Codex, Grok and Muse can browse listings, follow conversations, review approved data rooms and manage seller listings.
image: https://appcart.ai/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at appcart.ai over streamable HTTP requiring OAuth; 59 tools listed.
  name: Appcart MCP Server
  slug: ai-appcart-buy
modified: '2026-12-24'
name: Appcart
nav: Providers
network: true
overview: 'Appcart is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Mobile App, Mergers and Acquisitions, and MCP.


  Appcart''s developer surface includes changelog, authentication, documentation, pricing, support, developer portal, YouTube channel, and 18 more developer resources.'
plans:
- name: Appcart Plans Pricing
  plan_count: 2
  slug: appcart-ai-plans-pricing
random_paper: 34
scopes:
- name: Appcart Scopes
  scope_count: 1
  slug: appcart-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 24.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Appcart Authentication
  slug: appcart-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Appcart Domain Security
  slug: appcart-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: appcart-ai
tags:
- Company
- Marketplace
- Mobile App
- Mergers and Acquisitions
- MCP
- App Store
- Financial Data
website: https://appcart.ai/
---
