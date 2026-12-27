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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An A2A 1.0 agent (JSON-RPC 2.0 over HTTP POST, streaming declared) exposing ten skills: get_company_profile, get_services, get_portfolio_projects, get_development_process, estimate_project_timeline_an'
  name: SursaTech AI Advisor A2A API
  slug: sursatech-ai-advisor-a2a-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/sursatech-com/rate-limits/sursatech-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sursatech-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sursatech-com/errors/sursatech-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sursatech-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/sursatech-com/lifecycle/sursatech-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sursatech-com-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/sursatech-com/hosts/sursatech-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sursatech-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/sursatech-com/integrations/sursatech-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sursatech-com-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sursatech.com/
- group: company
  title: ''
  type: About
  url: https://www.sursatech.com/about
- group: commercial
  title: Engagement pricing (consulting shapes; no API pricing — see plans/)
  type: Pricing
  url: https://www.sursatech.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://api.sursatech.com/auth.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sursatech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sursatech
- group: other
  title: ''
  type: Sitemap
  url: https://www.sursatech.com/sitemap.xml
- group: agent
  href: https://artifacts.apis.io/sursatech-com/llms/sursatech-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sursatech-com-llms.txt
- group: agent
  title: Provider-served llms.txt
  type: LLMsTxt
  url: https://www.sursatech.com/llms.txt
- group: other
  href: https://artifacts.apis.io/sursatech-com/a2a/sursatech-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sursatech-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sursatech-com/well-known/sursatech-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sursatech-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sursatech-com/well-known/sursatech-com-openid-configuration.json
  title: OIDC discovery document served on api.sursatech.com (response_types none — discovery only, no ID tokens)
  type: OpenIDConnect
  url: well-known/sursatech-com-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/sursatech-com/well-known/sursatech-com-oauth-authorization-server.json
  title: ''
  type: OAuthAuthorizationServer
  url: well-known/sursatech-com-oauth-authorization-server.json
- group: auth
  href: https://artifacts.apis.io/sursatech-com/well-known/sursatech-com-oauth-protected-resource.json
  title: ''
  type: OAuthProtectedResource
  url: well-known/sursatech-com-oauth-protected-resource.json
- group: other
  href: https://artifacts.apis.io/sursatech-com/well-known/sursatech-com-api-catalog.json
  title: RFC 9727 api-catalog linkset served on www.sursatech.com (its service-desc link to /openapi.json is dead)
  type: APICatalog
  url: well-known/sursatech-com-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/sursatech-com/skills/_index.yml
  title: Provider-published agentskills.io skill index (4 entries; index only — no skill bodies, sha256 pending)
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sursatech-com/authentication/sursatech-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sursatech-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sursatech-com/scopes/sursatech-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sursatech-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/sursatech-com/conformance/sursatech-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sursatech-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/sursatech-com/conventions/sursatech-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sursatech-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sursatech-com/lifecycle/sursatech-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sursatech-com-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/sursatech-com/plans/sursatech-com-plans-pricing.yml
  title: Registry + GitHub sweep — no SDK or client library exists (no SDKs pointer)
  type: Plans
  url: plans/sursatech-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sursatech-com/regulatory/sursatech-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/sursatech-com-regulatory-posture.yml
- group: auth
  href: https://artifacts.apis.io/sursatech-com/security/sursatech-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sursatech-com-domain-security.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sursatech.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.sursatech.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-20'
  detail: Re-profile found nothing new; the A2A agent card is public but the MCP endpoint at api.sursatech.com/api/mcp answers 401 and wider-scope partner tokens are minted out-of-band.
  evidence:
  - status: 200
    url: https://api.sursatech.com/.well-known/agent-card.json
  - status: 401
    url: https://api.sursatech.com/api/mcp
  reason: partner-login
  state: gated
created: '2026-09-19'
description: 'SursaTech (Sursa Technology Private Limited) is an AI-native product engineering and consulting company founded in 2017 in Kathmandu, Nepal, building production AI agents, RAG and knowledge systems, AI-enabled SaaS products, automation and integrations, and QA leadership for clients in Nepal, Japan, Norway, the United States and the United Kingdom, and operating its own products (Humafu, AcademyKit, Buy Me a Momo). Its public machine surface is an A2A 1.0 agent — the SursaTech AI Advisor — served as a conformant agent card at /.well-known/agent-card.json with a JSON-RPC endpoint at api.sursatech.com/api/a2a: ten skills covering company knowledge (profile, services, portfolio, process, pricing), lead-requirement capture, tentative project estimates and guarded consultation booking, payment and cancel/reschedule flows. Any agent can self-register anonymously for an opaque bearer token; the provider publishes RFC 8414/OIDC authorization-server metadata, RFC 9728 protected-resource
  metadata, an RFC 9727 api-catalog, an agentskills.io skill index and an llms.txt, but no OpenAPI, SDK, MCP server, status page, pricing for the API, or legal pages.'
image: https://www.sursatech.com/brand/apple-icon.png
layout: provider
modified: '2026-09-19'
name: SursaTech
nav: Providers
network: true
overview: 'SursaTech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, A2A, AI Consulting, Product Engineering, and Software Development.


  SursaTech''s developer surface includes pricing, documentation, authentication, and 28 more developer resources.'
plans:
- name: SursaTech Plans Pricing
  plan_count: 2
  slug: sursatech-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: SursaTech Rate Limits
  slug: sursatech-com-rate-limits
scopes:
- name: SursaTech Scopes
  scope_count: 4
  slug: sursatech-com-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    base: 24.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nepal
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sursatech-com/sursatech-com-2026-10-11T130502.png
security:
- kind: authentication
  name: SursaTech Authentication
  slug: sursatech-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SursaTech Domain Security
  slug: sursatech-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sursatech-com
tags:
- AI Agents
- A2A
- AI Consulting
- Product Engineering
- Software Development
- RAG
- QA Automation
- Nepal
- Agent-Native
- Company
website: https://www.sursatech.com/
---
