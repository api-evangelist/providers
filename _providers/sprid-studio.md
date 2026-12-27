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
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Sprid is a SaaS platform that lets agents run marketing for your product, drafting and scheduling social media posts across major platforms.
  name: Sprid API
  slug: sprid-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/sprid-studio/cli/sprid-studio-cli.yml
  title: ''
  type: CLI
  url: cli/sprid-studio-cli.yml
- group: agent
  href: https://artifacts.apis.io/sprid-studio/llms/sprid-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprid-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/sprid-studio/well-known/sprid-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sprid-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/sprid-studio/hosts/sprid-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sprid-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/sprid-studio/vendors/sprid-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sprid-studio-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://sprid.studio/docs/tracking
- group: auth
  href: https://artifacts.apis.io/sprid-studio/security/sprid-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprid-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sprid.studio/
- group: other
  title: ''
  type: Description
  url: https://sprid.studio/
- group: other
  title: ''
  type: Image
  url: https://sprid.studio/og/index.png
- group: docs
  title: ''
  type: Documentation
  url: https://sprid.studio/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sprid.studio/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprid.studio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprid.studio/privacy
- group: start
  title: ''
  type: SignUp
  url: https://sprid.studio/start
coverage:
  checked: '2026-11-25'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://sprid.studio/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sprid is a SaaS platform that lets agents run marketing for your product. It drafts social media posts, schedules them across Instagram, TikTok, YouTube, LinkedIn, Facebook, X, and Pinterest, and uses AI to optimize content. Users can preview, approve, or edit drafts before publishing. Plans start at $39/month with credits for AI image generation and video rendering. The service includes analytics on post performance and integrates with popular ad and analytics tools.
image: https://sprid.studio/og/index.png
layout: provider
modified: '2026-11-25'
name: Sprid
nav: Providers
network: true
overview: 'Sprid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketing, Artificial Intelligence, Automation, Software-as-a-Service, and Social Media.


  Sprid''s developer surface includes CLI, getting-started guide, documentation, pricing, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Sprid Domain Security
  slug: sprid-studio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sprid-studio
tags:
- Marketing
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Social Media
website: https://sprid.studio/
---
