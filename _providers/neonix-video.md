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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Neonix video editing platform, as documented in the developer docs.
  name: Neonix Video API
  slug: neonix-video-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neonix-video/llms/neonix-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neonix-video-llms.txt
- group: other
  href: https://artifacts.apis.io/neonix-video/hosts/neonix-video-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neonix-video-hosts.yml
- group: other
  href: https://artifacts.apis.io/neonix-video/vendors/neonix-video-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neonix-video-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.neonix.video/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.neonix.video/docs/mcp/claude
- group: auth
  href: https://artifacts.apis.io/neonix-video/security/neonix-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neonix-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neonix.video/
- group: docs
  title: ''
  type: Documentation
  url: https://www.neonix.video/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neonix.video/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neonix.video/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation is public but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://www.neonix.video/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Neonix is an AI‑enhanced video editing platform for Windows, macOS and iPhone. It offers timeline‑based editing, motion‑shaping tools, and an AI Agent that assists users in creating and refining video projects. The service focuses on desktop and mobile workflows, aiming to streamline professional‑grade video production with intelligent automation.
image: https://www.neonix.video/opengraph-image-pwu6ef?14598c475096fc4c
layout: provider
modified: '2026-11-19'
name: Neonix
nav: Providers
network: true
overview: 'Neonix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Editing, Artificial Intelligence, Desktop, and macOS.


  Neonix''s developer surface includes getting-started guide, documentation, and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neonix Domain Security
  slug: neonix-video-domain-security
  summary_line: TLSv1.3 · HSTS
slug: neonix-video
tags:
- Company
- Video Editing
- Artificial Intelligence
- Desktop
- macOS
- I Phone
website: https://neonix.video/
---
