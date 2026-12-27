---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/zabio-ai/vendors/zabio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zabio-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zabio-ai/authentication/zabio-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zabio-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zabio-ai/llms/zabio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zabio-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/zabio-ai/hosts/zabio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zabio-ai-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://zabio.ai/status/
- group: start
  title: ''
  type: Sandbox
  url: https://zabio.ai/playground/
- group: company
  title: ''
  type: Newsroom
  url: https://zabio.ai/news/
- group: start
  title: ''
  type: Login
  url: https://app.zabio.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/remarkablecloud
- group: operate
  title: ''
  type: ChangeLog
  url: https://zabio.ai/docs/cloud/changelog/
- group: auth
  href: https://artifacts.apis.io/zabio-ai/security/zabio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zabio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zabio.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://zabio.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://zabio.ai/docs/core/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://zabio.ai/docs/core/quickstart/
- group: commercial
  title: ''
  type: Pricing
  url: https://zabio.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.zabio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.zabio.ai/privacy
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on documented hosts.
  evidence:
  - status: 530
    url: https://api.zabio.ai/openapi.json
  - status: 522
    url: https://zabio.ai/docs/core/api-reference/openapi.json
  - status: 530
    url: https://zabio.ai/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Zabio provides an LLM routing platform that automatically selects the cheapest compatible model from over 396 models across 42 providers, dramatically reducing AI usage costs for developers. The service offers a unified API compatible with OpenAI and Anthropic, includes features like prompt‑injection guards, real‑time voice, and multimodal support, and presents a transparent pricing calculator. Zabio aims to simplify integration, lower expenses, and give developers control over model selection without managing multiple vendor accounts.
image: https://zabio.ai/og/zabio-en.png
layout: provider
modified: '2026-11-28'
name: Zabio
nav: Providers
network: true
overview: 'Zabio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LLM, Artificial Intelligence, Routing, and Cost Optimization.


  Zabio''s developer surface includes authentication, sandbox, changelog, documentation, API reference, getting-started guide, pricing, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 17.9
      score: 16.2
      weight: 0.15
    base: 26.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.32
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zabio Authentication
  slug: zabio-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zabio Domain Security
  slug: zabio-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: zabio-ai
tags:
- Company
- LLM
- Artificial Intelligence
- Routing
- Cost Optimization
- Multi-Modal
website: https://zabio.ai/
---
