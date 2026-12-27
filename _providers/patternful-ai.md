---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Patternful AI Agentic Access
  operation_count: 4
  slug: patternful-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: MCP JSON-RPC API for image, video, audio and pattern generation tools.
  name: Patternful MCP
  slug: patternful-mcp
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/patternful-ai/agentic-access/patternful-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patternful-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/patternful-ai/plans/patternful-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patternful-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/patternful-ai/rules/patternful-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/patternful-ai-rules.yml
- group: auth
  href: https://artifacts.apis.io/patternful-ai/security/patternful-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/patternful-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patternful-ai/authentication/patternful-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patternful-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/patternful-ai/errors/patternful-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/patternful-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/patternful-ai/conformance/patternful-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patternful-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/patternful-ai/llms/patternful-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patternful-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/patternful-ai/mcp/patternful-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/patternful-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/patternful-ai/well-known/patternful-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patternful-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/patternful-ai/well-known/patternful-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patternful-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/patternful-ai/hosts/patternful-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/patternful-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/patternful-ai/vendors/patternful-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/patternful-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patternful.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://patternful.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patternful.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://patternful.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://patternful.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/patternful-ai/scopes/patternful-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/patternful-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/patternful-ai/security/patternful-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patternful-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patternful-ai/security/patternful-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patternful-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patternful.ai
- group: docs
  title: ''
  type: Documentation
  url: https://patternful.ai/plugin/methods
- group: commercial
  title: ''
  type: Pricing
  url: https://patternful.ai/pricing
- group: operate
  title: ''
  type: Contact
  url: https://patternful.ai/contact
- group: other
  title: ''
  type: Features
  url: https://patternful.ai/features
created: '2026-12-21'
description: Patternful AI is an AI‑powered creative platform that generates, edits, and upscales images, videos, audio, and pattern designs. It offers a suite of tools for brands, stores, and creators to produce visual content at scale, supporting customization, high‑resolution output, and integration via its hosted MCP server with OAuth 2.1. The service is open‑source friendly, licensed under Apache‑2.0, and provides extensive documentation and SDKs for developers.
image: https://patternful.ai/logo512.png
layout: provider
mcp_servers:
- description: Remote MCP server at patternful.ai.
  name: Patternful AI MCP Server
  slug: patternful-ai-mcp-yml
modified: '2026-12-21'
name: Patternful AI
nav: Providers
network: true
overview: 'Patternful AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Audio Generation, and Pattern Design.


  The Patternful AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Patternful AI''s developer surface includes authentication, signup flow, engineering blog, API reference, documentation, pricing, and 20 more developer resources.'
plans:
- name: Patternful AI Plans Pricing
  plan_count: 4
  slug: patternful-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Patternful AI API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: patternful-ai-rules
scopes:
- name: Patternful AI Scopes
  scope_count: 3
  slug: patternful-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 17.9
      score: 37.4
      weight: 0.15
    base: 31.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Patternful AI Authentication
  slug: patternful-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Patternful AI Domain Security
  slug: patternful-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Patternful AI Vulnerability Disclosure
  slug: patternful-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: patternful-ai
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Audio Generation
- Pattern Design
- Company
website: https://patternful.ai
---
