---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    mcp_registry_listing: na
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatic generation of whiteboard-animation and illustrated explainer videos from prompts, scripts, documents and uploaded files, with endpoints to generate videos, upload files, chec
  name: Golpo AI Video Generation API
  slug: golpo-ai-video-generation-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/golpo/rate-limits/golpo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/golpo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/golpo/plans/golpo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/golpo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/golpo/changelog/golpo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/golpo-changelog.yml
- group: design
  href: https://artifacts.apis.io/golpo/conventions/golpo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/golpo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/golpo/authentication/golpo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/golpo-authentication.yml
- group: operate
  href: https://artifacts.apis.io/golpo/lifecycle/golpo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/golpo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golpo/lifecycle/golpo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/golpo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/golpo/errors/golpo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/golpo-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/golpo/llms/golpo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/golpo-llms.txt
- group: agent
  href: https://artifacts.apis.io/golpo/mcp/golpo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/golpo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/golpo/well-known/golpo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/golpo-well-known.yml
- group: other
  href: https://artifacts.apis.io/golpo/hosts/golpo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/golpo-hosts.yml
- group: build
  href: https://artifacts.apis.io/golpo/integrations/golpo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/golpo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/golpo/vendors/golpo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/golpo-vendors.yml
- group: build
  href: https://artifacts.apis.io/golpo/packages/golpo-packages.yml
  title: ''
  type: SDKs
  url: packages/golpo-packages.yml
- group: build
  href: https://artifacts.apis.io/golpo/packages/golpo-packages.yml
  title: ''
  type: Packages
  url: packages/golpo-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://video.golpoai.com/affiliate/signup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.golpoai.com</code
- group: company
  title: ''
  type: Website
  url: https://video.golpoai.com/
- group: company
  title: ''
  type: About
  url: https://video.golpoai.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://video.golpoai.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://video.golpoai.com/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://video.golpoai.com/guide/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://video.golpoai.com/releasenotes
- group: commercial
  title: ''
  type: Pricing
  url: https://video.golpoai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://video.golpoai.com/support
- group: agent
  title: ''
  type: MCP
  url: https://video.golpoai.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://video.golpoai.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://video.golpoai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://video.golpoai.com/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/GolpoAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/golpo-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@golpo-video
- group: auth
  href: https://artifacts.apis.io/golpo/security/golpo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/golpo-domain-security.yml
created: '2026-12-16'
description: Golpo AI (a product of Red Tree Inc., backed by Y Combinator, founded 2024 by Stanford computer-science brothers Shraman Kar and Shreyas Kar) is an AI video generator that turns prompts, scripts, documents, PDFs, slides, audio or video into whiteboard-animation and illustrated explainer videos with narration and timing produced automatically. It offers a web studio, a REST API with Node and Python SDKs and webhooks for programmatic video generation, and a plugin/MCP connector for ChatGPT, Claude, Gemini and Grok. 'Golpo' means stories in Bengali.
image: https://video.golpoai.com/golpo-logo.png
layout: provider
mcp_servers:
- description: 'Golpo publishes a hosted remote MCP connector (OAuth sign-in) for ChatGPT, Claude, Gemini and Grok, and a separate open-source local stdio MCP server (PyPI golpo-mcp, run with uvx) authenticated with '
  name: Golpo MCP
  slug: golpo-mcp
modified: '2026-12-16'
name: Golpo AI
nav: Providers
network: true
overview: 'Golpo AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Generation, Whiteboard Animation, and Explainer Videos.


  Golpo AI''s developer surface includes changelog, authentication, signup flow, API reference, documentation, getting-started guide, pricing, and 27 more developer resources.'
plans:
- name: Golpo AI Plans Pricing
  plan_count: 8
  slug: golpo-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Golpo AI Rate Limits
  slug: golpo-rate-limits
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 37.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.5
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Golpo AI Authentication
  slug: golpo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Golpo AI Domain Security
  slug: golpo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: golpo
tags:
- Company
- Artificial Intelligence
- Video Generation
- Whiteboard Animation
- Explainer Videos
- Generative AI
- Education
website: https://video.golpoai.com/
---
