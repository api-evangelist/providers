---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, remote Model Context Protocol server that lets an AI assistant create finished video and image ads from a plain-language brief. Streamable HTTP transport with browser-based OAuth 2.0 (PKCE + d
  name: Notch MCP Server
  slug: notch-mcp-server
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.usenotch.ai
- group: docs
  title: ''
  type: Documentation
  url: https://app.usenotch.ai/mcp/setup
- group: start
  title: ''
  type: GettingStarted
  url: https://app.usenotch.ai/mcp/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://app.usenotch.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.usenotch.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usenotch.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usenotch.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/7ekcRhWFYa
- group: company
  title: ''
  type: Blog
  url: https://www.usenotch.ai/blog
- group: agent
  href: https://artifacts.apis.io/sesame-labs/mcp/sesame-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sesame-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sesame-labs/llms/sesame-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sesame-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/sesame-labs/well-known/sesame-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sesame-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sesame-labs/authentication/sesame-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sesame-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/sesame-labs/conformance/sesame-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sesame-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sesame-labs/security/sesame-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sesame-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sesame-labs/plans/sesame-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sesame-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sesame-labs/rate-limits/sesame-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sesame-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sesame-labs/conventions/sesame-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sesame-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/sesame-labs/errors/sesame-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sesame-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sesame-labs/lifecycle/sesame-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sesame-labs-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/sesame-labs/terms/sesame-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sesame-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sesame-labs/privacy/sesame-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sesame-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sesame-labs/eligibility/sesame-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sesame-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sesame-labs/ai-preferences/sesame-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sesame-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sesame-labs/data-license/sesame-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sesame-labs-data-license.yml
created: '2026-07-17'
description: 'Sesame Labs is the San Francisco company behind Notch (usenotch.ai), an AI-powered advertising platform that generates finished, ready-to-run video and image ads from a plain-language brief — script, AI avatar, voiceover, b-roll footage, captions, and the full edit — rather than isolated clips. Notch is distributed to agents primarily as a hosted, remote Model Context Protocol (MCP) connector at app.usenotch.ai/mcp: any MCP-capable client (Claude, Claude Code, ChatGPT) connects over streamable HTTP with browser-based OAuth 2.0 sign-in and no API keys, then briefs Notch like a teammate to produce ads that land in the user''s workspace. Sesame Labs is a portfolio company of Wing Venture Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sesame-labs.png
layout: provider
mcp_servers:
- description: Notch turns a product page and plain-language brief into a finished video or image ad. Connect it over MCP to create, review, and edit ads from your AI chat. Ads created over MCP land in the user's No
  name: Sesame Labs MCP Server
  slug: notch
modified: '2026-08-13'
name: Sesame Labs
nav: Providers
network: true
overview: 'Sesame Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Video, and Marketing.


  Sesame Labs'' developer surface includes documentation, getting-started guide, pricing, signup flow, support, engineering blog, authentication, and 18 more developer resources.'
plans:
- name: Sesame Labs Plans Pricing
  plan_count: 4
  slug: sesame-labs-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Sesame Labs Rate Limits
  slug: sesame-labs-rate-limits
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    base: 31.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 32.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sesame-labs/sesame-labs-2026-09-02T155018.png
security:
- kind: authentication
  name: Sesame Labs Authentication
  slug: sesame-labs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sesame Labs Domain Security
  slug: sesame-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sesame-labs
tags:
- Company
- Artificial Intelligence
- Advertising
- Video
- Marketing
- Generative AI
- MCP
- Agents
website: https://www.usenotch.ai
---
