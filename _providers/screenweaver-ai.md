---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ScreenWeaver API provides AI‑powered screenwriting capabilities via a developer portal.
  name: ScreenWeaver API
  slug: screenweaver-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/screenweaver-ai/llms/screenweaver-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenweaver-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenweaver-ai/well-known/screenweaver-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenweaver-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenweaver-ai/hosts/screenweaver-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenweaver-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenweaver-ai/vendors/screenweaver-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenweaver-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.screenweaver.ai/press
- group: company
  title: ''
  type: Blog
  url: https://www.screenweaver.ai/blog
- group: auth
  href: https://artifacts.apis.io/screenweaver-ai/security/screenweaver-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenweaver-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenweaver.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.screenweaver.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.screenweaver.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.screenweaver.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.screenweaver.ai/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.screenweaver.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.screenweaver.ai/terms
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found at the API host despite probing known paths.
  evidence:
  - status: 0
    url: https://api.screenweaver.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScreenWeaver provides AI‑powered screenwriting and script‑writing software that helps creators write, storyboard, and generate video content. The platform offers a free writing plan, paid generation credits, and integrates with models like Claude, ChatGPT, and Seedance. It emphasizes user ownership of content, privacy, and supports collaboration for studios. Documentation, pricing, and a knowledge academy are available on its website.
image: https://www.screenweaver.ai/assets/og/screenweaver-homepage-og.png
layout: provider
modified: '2026-11-23'
name: ScreenWeaver
nav: Providers
network: true
overview: 'ScreenWeaver is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Screenwriting, Creative Tools, Video Generation, and Collaboration.


  ScreenWeaver''s developer surface includes engineering blog, documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 16.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.34
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScreenWeaver Domain Security
  slug: screenweaver-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: screenweaver-ai
tags:
- Artificial Intelligence
- Screenwriting
- Creative Tools
- Video Generation
- Collaboration
website: https://screenweaver.ai/
---
