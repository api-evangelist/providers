---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://contra.com/public-api
  baseurl_source: declared
  description: The Public Api API from Contra — 3 operation(s) for public api.
  name: Contra Public Api
  slug: contra-public-api-api
artifact_total: 8
collections:
- collection_type: open
  name: Contra Public Public Api API
  slug: open-contra-public-api-api
common:
- group: other
  href: https://artifacts.apis.io/contra/overlays/contra-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/contra-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://contra.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/contra/contra-sdk
- group: company
  title: ''
  type: Blog
  url: https://contra.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://contra.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://contra.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contra.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contra.com/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contra
- group: operate
  title: ''
  type: StatusPage
  url: https://status.contra.com
- group: agent
  href: https://artifacts.apis.io/contra/mcp/contra-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/contra-mcp.yml
- group: auth
  href: https://artifacts.apis.io/contra/authentication/contra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contra-authentication.yml
- group: auth
  href: https://artifacts.apis.io/contra/scopes/contra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/contra-scopes.yml
- group: agent
  href: https://artifacts.apis.io/contra/well-known/contra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contra-well-known.yml
- group: build
  href: https://artifacts.apis.io/contra/packages/contra-packages.yml
  title: ''
  type: Packages
  url: packages/contra-packages.yml
- group: build
  href: https://artifacts.apis.io/contra/packages/contra-packages.yml
  title: ''
  type: SDKs
  url: packages/contra-packages.yml
- group: design
  href: https://artifacts.apis.io/contra/conformance/contra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contra-conformance.yml
- group: design
  href: https://artifacts.apis.io/contra/errors/contra-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/contra-error-codes.yml
- group: design
  href: https://artifacts.apis.io/contra/lifecycle/contra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/contra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/contra/conventions/contra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contra-conventions.yml
- group: design
  href: https://artifacts.apis.io/contra/data-model/contra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contra-data-model.yml
- group: auth
  href: https://artifacts.apis.io/contra/security/contra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/contra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/contra/llms/contra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/contra/terms/contra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/contra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/contra/privacy/contra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/contra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/contra/eligibility/contra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/contra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/contra/ai-preferences/contra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/contra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/contra/data-license/contra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/contra-data-license.yml
created: '2026-07-17'
description: Contra is an independent-first, commission-free freelance marketplace and professional network for the jobs and skills of the future, founded in 2019 by Ben Huffman and Gajus Kuizinas and backed by Cowboy Ventures, Unusual Ventures, and NEA. Independents build a portfolio, get discovered, and manage work from inquiry to contract to payment without platform commissions. For developers, Contra exposes a read-only Public API (programs, filters, and expert profiles under https://contra.com/public-api/, authenticated with an X-API-Key header), an attribute-driven Webflow SDK, a React UI-kit, and a hosted, OAuth 2.1-protected Model Context Protocol (MCP) server at https://contra.com/mcp (scope mcp:tools).
image: https://contra.com/static/opengraph-assets/v2/fallbacks/contra-fallback-open-graph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at contra.com over HTTP.
  name: Contra MCP
  slug: contra-mcp
modified: '2026-09-16'
name: Contra
nav: Providers
network: true
overview: 'Contra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Api. Tagged areas include Company, Future Of Work, Freelance Marketplace, Talent, and Hiring.


  The Contra catalog on APIs.io includes 1 Spectral governance ruleset.


  Contra''s developer surface includes documentation, engineering blog, pricing, signup flow, authentication, and 24 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Contra API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: contra-rules
scopes:
- name: Contra Scopes
  scope_count: 1
  slug: contra-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    base: 40.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.54
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 40.0
    developer_ergonomics: 32.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 42.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/contra/contra-2026-07-25T210337.png
security:
- kind: authentication
  name: Contra Authentication
  slug: contra-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Contra Domain Security
  slug: contra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Find and filter experts in a Contra program
  slug: contra-find-experts
slug: contra
tags:
- Company
- Future Of Work
- Freelance Marketplace
- Talent
- Hiring
- Professional Network
- MCP
- Developer API
website: https://contra.com
---
