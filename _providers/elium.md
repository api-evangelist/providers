---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Elium's single GraphQL endpoint, served per tenant at https://{platform}.elium.com/graphql. 17 queries, 206 mutations and 18 subscriptions over 1128 type definitions, covering stories (content), space
  name: Elium GraphQL API
  slug: elium-graphql-api
- description: A remote Model Context Protocol server, announced 3 June 2026, served per tenant at https://{platform}.elium.com/services/mcp with OAuth 2.0 authorization and optional Dynamic Client Registration. Thr
  name: Elium MCP Server
  slug: elium-mcp-server
artifact_total: 16
asyncapis:
- description: ''
  name: Elium Events
  slug: elium-events
common:
- group: company
  title: ''
  type: Website
  url: https://elium.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://learn.elium.com/en/api/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.elium.com/en/api/
- group: docs
  title: ''
  type: APIReference
  url: https://learn.elium.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.elium.com/en/api/getting_started/quick_start
- group: operate
  title: ''
  type: Support
  url: https://help.elium.com/en/
- group: company
  title: ''
  type: Blog
  url: https://elium.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://elium.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://elium.com/free-trial
- group: start
  title: ''
  type: Login
  url: https://elium.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elium.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elium.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.elium.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://elium.com/changelog
- group: operate
  href: https://artifacts.apis.io/elium/changelog/elium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elium-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://elium.com/trust/controls
- group: auth
  title: ''
  type: Compliance
  url: https://elium.com/trust
- group: agent
  href: https://artifacts.apis.io/elium/mcp/elium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elium-mcp.yml
- group: agent
  href: https://artifacts.apis.io/elium/llms/elium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elium-llms.txt
- group: agent
  href: https://artifacts.apis.io/elium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/elium/authentication/elium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elium-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elium/scopes/elium-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/elium-scopes.yml
- group: design
  href: https://artifacts.apis.io/elium/conventions/elium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/elium-conventions.yml
- group: design
  href: https://artifacts.apis.io/elium/errors/elium-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/elium-error-codes.yml
- group: design
  href: https://artifacts.apis.io/elium/lifecycle/elium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/elium-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/elium/conformance/elium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elium-conformance.yml
- group: design
  href: https://artifacts.apis.io/elium/data-model/elium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elium-data-model.yml
- group: build
  href: https://artifacts.apis.io/elium/packages/elium-packages.yml
  title: ''
  type: Packages
  url: packages/elium-packages.yml
- group: commercial
  href: https://artifacts.apis.io/elium/plans/elium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/elium/rate-limits/elium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/elium-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/elium/security/elium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elium-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elium/security/elium-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elium-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elium/security/elium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elium-domain-security.yml
- group: other
  href: https://artifacts.apis.io/elium/privacy/elium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/elium/compliance/elium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/elium-compliance.yml
created: '2026-08-17'
description: 'Elium is a European enterprise knowledge-management SaaS platform, founded in 2007 as Knowledge Plaza and renamed Elium in 2017, headquartered in Louvain-la-Neuve, Belgium. Teams capture, validate and govern company knowledge as structured articles - which Elium calls "stories" - inside spaces, using templates, multi-step approval, expiration management, duplicate and gap detection, and in-place multilingual translation. The same governed corpus is then served to people and to AI agents through AI search, smart assistants, external portals and integrations. Programmatically Elium is a GraphQL provider, not a REST one: each customer platform serves its own per-tenant GraphQL endpoint with 17 queries, 206 mutations and 18 subscriptions, documented in a fully published SpectaQL reference, secured with OAuth 2.0 on a single apiv1 scope. In June 2026 Elium added a per-tenant remote Model Context Protocol server exposing three read-only knowledge tools to ChatGPT, Claude and custom
  agents. API and MCP access are Enterprise-plan only. Elium is ISO/IEC 27001:2022 certified and SecNumCloud-qualified, with EU-default and sovereign French hosting options.'
finops:
- has_sources: true
  method: derived
  name: Elium Finops
  primary_unit: user
  service_category: ''
  slug: elium-finops
  template: false
image: https://elium.com/logos/elium-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at {platform}.elium.com over HTTP requiring OAuth; 3 tools listed.
  name: Elium MCP Server
  slug: elium
modified: '2026-08-17'
name: Elium
nav: Providers
network: true
overview: 'Elium is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Knowledge Management, Knowledge Base, and Enterprise Search.


  The Elium catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Elium''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 28 more developer resources.'
plans:
- name: Elium Plans Pricing
  plan_count: 3
  slug: elium-plans-pricing
- name: Elium Price Estimates
  plan_count: 0
  slug: elium-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: Elium Rate Limits
  slug: elium-rate-limits
scopes:
- name: Elium Scopes
  scope_count: 1
  slug: elium-scopes
  summary_line: 1 scope · authorizationCode/password
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    base: 47.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 52.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elium/elium-2026-09-02T145347.png
security:
- kind: authentication
  name: Elium Authentication
  slug: elium-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Elium Domain Security
  slug: elium-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Elium Vulnerability Disclosure
  slug: elium-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Elium Trust Center
  slug: elium-trust-center
  summary_line: ISO/IEC 27001:2022, SecNumCloud, GDPR, EU AI Act, EcoVadis Silver
skill_count: 3
skills:
- name: Connect an AI assistant to Elium over MCP
  slug: elium-connect-an-ai-assistant
  url: https://artifacts.apis.io/elium/skills/elium-connect-an-ai-assistant.md
- name: Publish and update an Elium story
  slug: elium-publish-a-story
  url: https://artifacts.apis.io/elium/skills/elium-publish-a-story.md
- name: Search the Elium knowledge base and read an article
  slug: elium-search-knowledge-base
  url: https://artifacts.apis.io/elium/skills/elium-search-knowledge-base.md
slug: elium
tags:
- Company
- Software-as-a-Service
- Knowledge Management
- Knowledge Base
- Enterprise Search
- AI Search
- GraphQL
- MCP
- Collaboration
- Documentation
- RAG
- Europe
website: https://elium.com/
---
