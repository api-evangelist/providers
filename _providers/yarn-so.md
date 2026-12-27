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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Pay-as-you-go REST API from Yarn Labs serving Yarn''s purpose-built audio models - Quebec (word-timed English transcription and forced alignment, POST /quebec/transcribe and /quebec/align) and Burbank '
  name: Yarn Labs API
  slug: yarn-labs-api
- description: Remote Streamable HTTP MCP server that connects Yarn to Claude, ChatGPT or Codex so users can make, edit, review, share and export Yarn videos from a chat. OAuth-protected (Bearer, scope "yarn"); an a
  name: Yarn MCP Server
  slug: yarn-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/yarn-so/rate-limits/yarn-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yarn-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yarn-so/plans/yarn-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yarn-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yarn-so/conventions/yarn-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yarn-so-conventions.yml
- group: auth
  href: https://artifacts.apis.io/yarn-so/security/yarn-so-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/yarn-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yarn-so/authentication/yarn-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yarn-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yarn-so/scopes/yarn-so-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/yarn-so-scopes.yml
- group: design
  href: https://artifacts.apis.io/yarn-so/errors/yarn-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yarn-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yarn-so/conformance/yarn-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yarn-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yarn-so/llms/yarn-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yarn-so-llms.txt
- group: other
  href: https://artifacts.apis.io/yarn-so/a2a/yarn-so-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yarn-so-a2a.yml
- group: auth
  href: https://artifacts.apis.io/yarn-so/well-known/yarn-so-yarn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yarn-so-yarn-security.txt
- group: auth
  href: https://artifacts.apis.io/yarn-so/well-known/yarn-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yarn-so-security.txt
- group: agent
  href: https://artifacts.apis.io/yarn-so/well-known/yarn-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yarn-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/yarn-so/hosts/yarn-so-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yarn-so-hosts.yml
- group: build
  href: https://artifacts.apis.io/yarn-so/integrations/yarn-so-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/yarn-so-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yarn-so/vendors/yarn-so-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yarn-so-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.yarn.so
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yarn.so
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yarn.so/quickstart
- group: company
  title: ''
  type: Blog
  url: https://quebec.yarn.so/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yarn.so/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yarn.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yarn.so/privacy
- group: auth
  href: https://artifacts.apis.io/yarn-so/security/yarn-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yarn-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yarn-so/security/yarn-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yarn-so-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: Yarn documents a real REST API (Yarn Labs, labs.yarn.so - Quebec transcription/alignment and Burbank voice enhancement) only as plain-text curl examples and runs an OAuth-gated MCP server at mcp.yarn.so/mcp, but publishes no OpenAPI, AsyncAPI or GraphQL contract on labs.yarn.so, mcp.yarn.so, api.yarn.so or docs.yarn.so.
  evidence:
  - status: 200
    url: https://labs.yarn.so/
  - status: 404
    url: https://labs.yarn.so/openapi.json
  - status: 401
    url: https://mcp.yarn.so/mcp
  - status: 404
    url: https://mcp.yarn.so/openapi.json
  - status: 404
    url: https://api.yarn.so/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Yarn (yarn.so) is an AI video product for go-to-market (GTM) teams, backed by Y Combinator. Its agents make feature launch videos, product demos, explainers and personalized sales videos, which users refine in the Yarn editor (script-based editing, AI voices, screen recording, brand kits) and share or export. Yarn also connects to Claude, ChatGPT and Codex over MCP so videos can be made and edited from a chat, and runs Yarn Quebec, a forced-alignment and transcription lab project.
image: https://mintcdn.com/yarn/2UUVgTNIY9-fByNR/logo/light.svg
layout: provider
modified: '2026-12-24'
name: Yarn
nav: Providers
network: true
overview: 'Yarn is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Video, Video Generation, Product Demos, and Go-To-Market.


  Yarn''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Yarn Plans Pricing
  plan_count: 4
  slug: yarn-so-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Yarn Rate Limits
  slug: yarn-so-rate-limits
scopes:
- name: Yarn Scopes
  scope_count: 1
  slug: yarn-so-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 17.9
      score: 36.4
      weight: 0.15
    base: 32.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.61
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Yarn Authentication
  slug: yarn-so-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Yarn Domain Security
  slug: yarn-so-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Yarn Vulnerability Disclosure
  slug: yarn-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yarn-so
tags:
- Company
- AI Video
- Video Generation
- Product Demos
- Go-To-Market
- Sales Enablement
- MCP
- Generative AI
website: https://www.yarn.so
---
