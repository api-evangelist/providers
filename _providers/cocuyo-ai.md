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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that connects an existing Cocuyo account to an MCP-compatible assistant (Claude, ChatGPT, Codex, Cursor) or the Cocuyo CLI, letting it check balance and daily limits, list the connec
  name: Cocuyo MCP Connector
  slug: cocuyo-mcp-connector
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/cocuyo-ai/integrations/cocuyo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cocuyo-ai-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/cocuyo-ai/rate-limits/cocuyo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cocuyo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cocuyo-ai/plans/cocuyo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cocuyo-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cocuyo-ai/cli/cocuyo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cocuyo-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/cocuyo-ai/conventions/cocuyo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cocuyo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/cocuyo-ai/conventions/cocuyo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cocuyo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/security/cocuyo-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cocuyo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/authentication/cocuyo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cocuyo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/scopes/cocuyo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cocuyo-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/cocuyo-ai/conformance/cocuyo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cocuyo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cocuyo-ai/llms/cocuyo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cocuyo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cocuyo-ai/mcp/cocuyo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cocuyo-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/well-known/cocuyo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cocuyo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/cocuyo-ai/well-known/cocuyo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cocuyo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cocuyo-ai/hosts/cocuyo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cocuyo-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cocuyo-ai/packages/cocuyo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/cocuyo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/cocuyo-ai/packages/cocuyo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/cocuyo-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/security/cocuyo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cocuyo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cocuyo-ai/security/cocuyo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cocuyo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocuyo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cocuyo.ai/conectores.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cocuyo.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://cocuyo.ai/planes.html
- group: operate
  title: ''
  type: Community
  url: https://cocuyo.ai/comunidad.html
- group: company
  title: ''
  type: About
  url: https://cocuyo.ai/quienes-somos.html
- group: operate
  title: ''
  type: Support
  url: mailto:hola@cocuyo.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cocuyo.ai/terminos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocuyo.ai/privacidad.html
- group: other
  title: ''
  type: CookiePolicy
  url: https://cocuyo.ai/cookies.html
- group: commercial
  href: https://artifacts.apis.io/cocuyo-ai/terms/cocuyo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cocuyo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cocuyo-ai/privacy/cocuyo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cocuyo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cocuyo-ai/eligibility/cocuyo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cocuyo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cocuyo-ai/ai-preferences/cocuyo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cocuyo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cocuyo-ai/data-license/cocuyo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cocuyo-ai-data-license.yml
created: '2026-11-04'
description: Cocuyo (COCUYO™, a service of Cocuyo LLC) is an AI creative studio at cocuyo.ai for generating images, video and voice, bringing 30+ third-party models (Google Veo and Nano Banana, OpenAI, ByteDance Seedance, Kuaishou Kling, PixVerse, ElevenLabs and others) into one credit-based studio with interfaces in about 20 languages, plus free browser utilities and games. It publishes a remote MCP connector at https://cocuyo.ai/mcp (account-authorized) so Claude, ChatGPT, Codex and Cursor can quote, create and find generations, and a Cocuyo CLI.
image: https://cocuyo.ai/assets/brand/cocuyo-20260922/og-image-1200x630.png
layout: provider
mcp_servers:
- description: Official remote MCP server (streamable HTTP) from Cocuyo that connects an existing Cocuyo account to an MCP-compatible assistant (Claude, ChatGPT, Codex, Cursor) or the Cocuyo CLI to check balance, li
  name: Cocuyo MCP Connector
  slug: cocuyo-mcp-connector
modified: '2026-11-04'
name: Cocuyo
nav: Providers
network: true
overview: 'Cocuyo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Video Generation.


  Cocuyo''s developer surface includes CLI, authentication, documentation, pricing, support, and 29 more developer resources.'
plans:
- name: Cocuyo Plans Pricing
  plan_count: 5
  slug: cocuyo-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Cocuyo Rate Limits
  slug: cocuyo-ai-rate-limits
scopes:
- name: Cocuyo Scopes
  scope_count: 2
  slug: cocuyo-ai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 17.9
      score: 38.4
      weight: 0.15
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.06
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cocuyo Authentication
  slug: cocuyo-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cocuyo Domain Security
  slug: cocuyo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cocuyo Vulnerability Disclosure
  slug: cocuyo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cocuyo-ai
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Video Generation
- Text-to-Speech
- MCP
- Creative Tools
website: https://cocuyo.ai/
---
