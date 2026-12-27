---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol connector ('Ermy in your chats') that an AI chat app such as Claude or ChatGPT uses to send corrected language mistakes into the user's Ermy language passport. Streamable
  name: Ermy MCP Server
  slug: ermy-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/ermy-io/plans/ermy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ermy-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ermy-io/authentication/ermy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ermy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ermy-io/scopes/ermy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ermy-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ermy-io/well-known/ermy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ermy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ermy-io/hosts/ermy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ermy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ermy-io/integrations/ermy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ermy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ermy-io/vendors/ermy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ermy-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ermy-io/security/ermy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ermy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ermy.io/
- group: company
  title: ''
  type: Blog
  url: https://ermy.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://ermy.io/rss.xml
- group: start
  title: ''
  type: Login
  url: https://ermy.io/account/
- group: commercial
  title: ''
  type: Pricing
  url: https://ermy.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ermy.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://ermy.io/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ermy.io/terms/
- group: docs
  title: ''
  type: Documentation
  url: https://ermy.io/ermy-in-your-chats/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ermy.io/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ermy.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://ermy.io/mcp
  - status: 200
    url: https://ermy.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Ermy is a language-learning service published by Valkyria Technologies Limited, a Hong Kong company. It offers free adaptive level tests from A1 to C2, a language passport that measures each grammar point and vocabulary theme, and lessons, verb tables and exercises for Spanish, Portuguese, French, English and German. Its 'Ermy in your chats' connector is a remote MCP server, listed in the official MCP Registry, that lets Claude, ChatGPT or another MCP-capable app send the language mistakes it corrects into the user's passport for later practice, behind an OAuth sign-in and the Ermy Plus subscription.
image: https://ermy.io/og/en-home.png
layout: provider
mcp_servers:
- description: 'The language coach in your AI chats: it notes your mistakes and links you to Ermy to practice them.'
  name: Ermy MCP Server
  slug: io-ermy-ermy
modified: '2026-12-25'
name: Ermy
nav: Providers
network: true
overview: 'Ermy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, MCP, and EdTech.


  Ermy''s developer surface includes authentication, engineering blog, pricing, support, documentation, and 14 more developer resources.'
plans:
- name: Ermy Plans Pricing
  plan_count: 3
  slug: ermy-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Ermy Rate Limits
  slug: ermy-io-rate-limits
scopes:
- name: Ermy Scopes
  scope_count: 5
  slug: ermy-io-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 18.4
      score: 33.0
      weight: 0.15
    base: 24.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ermy Authentication
  slug: ermy-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ermy Domain Security
  slug: ermy-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ermy-io
tags:
- Company
- Education
- Language Learning
- MCP
- EdTech
- OAuth
website: https://ermy.io/
---
