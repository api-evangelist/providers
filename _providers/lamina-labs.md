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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Lamina Labs Agentic Access
  operation_count: 2
  slug: lamina-labs-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: 'The Simi API submits and retrieves whiteboard-style explainer video generation jobs. Submission is asynchronous: a job is created and returns immediately with job metadata, then the job is polled unti'
  name: Simi Video Generation API
  slug: simi
artifact_total: 9
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.laminalabs.ai/
- group: commercial
  href: https://artifacts.apis.io/lamina-labs/plans/lamina-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lamina-labs-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lamina-labs/security/lamina-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamina-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.laminalabs.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.laminalabs.ai/simi
- group: start
  title: ''
  type: SignUp
  url: https://app.laminalabs.ai/simi
- group: operate
  title: ''
  type: Support
  url: https://lamina-labs.cal.com/lamina
- group: agent
  href: https://artifacts.apis.io/lamina-labs/mcp/lamina-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lamina-labs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lamina-labs/authentication/lamina-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lamina-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lamina-labs/scopes/lamina-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lamina-labs-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lamina-labs/well-known/lamina-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lamina-labs-well-known.yml
- group: design
  href: https://artifacts.apis.io/lamina-labs/errors/lamina-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lamina-labs-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/lamina-labs/rate-limits/lamina-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lamina-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lamina-labs/conventions/lamina-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lamina-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/lamina-labs/conformance/lamina-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lamina-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/lamina-labs/lifecycle/lamina-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lamina-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lamina-labs/data-model/lamina-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lamina-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/lamina-labs/packages/lamina-labs-packages.yml
  title: ''
  type: Packages
  url: packages/lamina-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/lamina-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lamina-labs/agentic-access/lamina-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lamina-labs-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/lamina-labs/llms/lamina-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lamina-labs-llms.txt
created: '2026-07-17'
description: Lamina Labs is a San Francisco company (Y Combinator Spring 2026) building near-real-time video infrastructure for large language models. Its flagship product, Simi, turns prompts, documents, and AI-generated answers into whiteboard-style teaching videos in seconds, handling script writing, illustration, animation, and narration automatically, for durations from one minute to an hour and in over 80 languages. The company targets training, onboarding, product walkthroughs, sales, marketing, and educational use cases, with the stated goal of making video the default interface for AI communication. Lamina exposes Simi to agents through a public remote MCP server at https://api.laminalabs.ai/mcp, secured by an OAuth 2.1-style authorization server with PKCE, dynamic client registration, and job-scoped access tokens.
image: https://www.laminalabs.ai/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.laminalabs.ai over HTTP; 2 tools listed.
  name: Lamina Labs MCP Server
  slug: lamina-simi
modified: '2026-07-19'
name: Lamina Labs
nav: Providers
network: true
overview: 'Lamina Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video, Video Generation, and Machine Learning.


  Lamina Labs'' developer surface includes pricing, documentation, signup flow, support, authentication, and 16 more developer resources.'
plans:
- name: Lamina Labs Plans Pricing
  plan_count: 4
  slug: lamina-labs-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Lamina Labs Rate Limits
  slug: lamina-labs-rate-limits
scopes:
- name: Lamina Labs Scopes
  scope_count: 2
  slug: lamina-labs-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 18.4
      score: 20.2
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 22.8
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lamina-labs/lamina-labs-2026-08-07T171605.png
security:
- kind: authentication
  name: Lamina Labs Authentication
  slug: lamina-labs-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lamina Labs Domain Security
  slug: lamina-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Generate a Simi explainer video
  slug: lamina-labs-generate-explainer-video
  url: https://artifacts.apis.io/lamina-labs/skills/lamina-labs-generate-explainer-video.md
slug: lamina-labs
tags:
- Company
- Artificial Intelligence
- Video
- Video Generation
- Machine Learning
- Education
- Media
- MCP
- Content Generation
website: https://www.laminalabs.ai/
---
