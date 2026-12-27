---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: half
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for volunteering partners to list Goodera volunteer opportunities inside their own platform, create volunteering events against an opportunity, register and de-register volunteers, and record
  name: Goodera Developer API
  slug: goodera-developer-api
- description: Remote Model Context Protocol server announced as the first from a social impact company, exposing live Goodera volunteering data to AI agents and LLM workflows. Streamable HTTP transport at https://m
  name: Goodera MCP Server
  slug: goodera-mcp
artifact_total: 10
asyncapis:
- description: ''
  name: Goodera Webhooks
  slug: goodera-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.goodera.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.goodera.com/resources/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.goodera.com/resources/api
- group: company
  title: ''
  type: Blog
  url: https://www.goodera.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodera.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodera.com/pages/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.goodera.com/about/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.goodera.com/
- group: agent
  href: https://artifacts.apis.io/goodera/llms/goodera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodera-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodera/mcp/goodera-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/goodera-mcp.yml
- group: auth
  href: https://artifacts.apis.io/goodera/authentication/goodera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/goodera-authentication.yml
- group: design
  href: https://artifacts.apis.io/goodera/conventions/goodera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/goodera-conventions.yml
- group: design
  href: https://artifacts.apis.io/goodera/errors/goodera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/goodera-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/goodera/rate-limits/goodera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/goodera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/goodera/plans/goodera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goodera-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/goodera/lifecycle/goodera-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/goodera-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/goodera/conformance/goodera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/goodera-conformance.yml
- group: build
  href: https://artifacts.apis.io/goodera/packages/goodera-packages.yml
  title: ''
  type: Packages
  url: packages/goodera-packages.yml
- group: design
  href: https://artifacts.apis.io/goodera/data-model/goodera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/goodera-data-model.yml
- group: agent
  href: https://artifacts.apis.io/goodera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/goodera/asyncapi/goodera-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/goodera-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/goodera/security/goodera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodera-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/goodera/terms/goodera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/goodera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/goodera/privacy/goodera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/goodera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/goodera/eligibility/goodera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/goodera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/goodera/ai-preferences/goodera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/goodera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/goodera/data-license/goodera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/goodera-data-license.yml
created: '2026-08-22'
description: Goodera is a B2B SaaS corporate volunteering and social impact platform that curates, hosts and manages employee volunteering programs for enterprises, working with a stated 50,000+ vetted nonprofit partners across 100+ countries in virtual, in-person, outdoor and in-office formats. For integrators it publishes a REST Developer API at developer-api.goodera.com covering volunteering opportunities, event creation, registrations and participation/hours tracking, authenticated with an x-api-key header, and it operates a remote Model Context Protocol server at mcp.goodera.com that exposes 19 anonymous-readable tools over the same events, clients, champions, activities, opportunities and master-data domains.
image: https://cdn.prod.website-files.com/62dadf7d66e2fb7047b69c6d/65709f96a6e543204c638376_Home%20opengraph.webp
layout: provider
mcp_servers:
- description: Remote Model Context Protocol server operated by Goodera. Announced on the Goodera blog as the first MCP server from a social impact company, bringing real-time volunteering data to AI agents and LLM-
  name: Goodera MCP Server
  slug: goodera-mcp-server
modified: '2026-08-22'
name: Goodera
nav: Providers
network: true
overview: 'Goodera is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Volunteering, Social Impact, CSR, and Employee Engagement.


  The Goodera catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Goodera''s developer surface includes API reference, documentation, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
plans:
- name: Goodera Plans Pricing
  plan_count: 0
  slug: goodera-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Goodera Rate Limits
  slug: goodera-rate-limits
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 35.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 37.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 7.1
  previous_composite: 35.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodera/goodera-2026-09-02T145625.png
security:
- kind: authentication
  name: Goodera Authentication
  slug: goodera-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Goodera Domain Security
  slug: goodera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: goodera-book-a-volunteering-event
  slug: goodera-book-a-volunteering-event
  url: https://artifacts.apis.io/goodera/skills/goodera-book-a-volunteering-event.md
- name: goodera-query-volunteering-data-over-mcp
  slug: goodera-query-volunteering-data-over-mcp
  url: https://artifacts.apis.io/goodera/skills/goodera-query-volunteering-data-over-mcp.md
slug: goodera
tags:
- Company
- Corporate Volunteering
- Social Impact
- CSR
- Employee Engagement
- Non-Profit
- Event
- Volunteering
- ESG
- MCP
website: https://www.goodera.com/
---
