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
- description: Provides video intelligence APIs that extract structured signals about brands, content, and creative elements from video assets.
  name: Qortex Video Analysis API
  slug: qortex-video-analysis-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qortex-ai/llms/qortex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qortex-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/qortex-ai/hosts/qortex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qortex-ai-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://qortex.ai/newsroom
- group: auth
  href: https://artifacts.apis.io/qortex-ai/security/qortex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qortex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qortex.ai
- group: docs
  title: ''
  type: Documentation
  url: https://qortex.ai/api-user-guide
- group: start
  title: ''
  type: DeveloperPortal
  url: https://qortex.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://qortex.ai/api-user-guide
- group: start
  title: ''
  type: GettingStarted
  url: https://qortex.ai/developers
- group: operate
  title: ''
  type: Support
  url: https://qortex.ai/contact?interest=api-access&from=%2F
- group: company
  title: ''
  type: Blog
  url: https://qortex.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qortex.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qortex.ai/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://avi.qortex.ai/api/mcp
  - status: 200
    url: https://www.qortex.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Qortex provides video intelligence APIs that extract structured signals about brands, content, and creative elements from video assets. Their platform offers content and creative intelligence models, delivering brand detection, logo recognition, scene understanding, and narrative analysis via a hosted API, enabling advertisers and product teams to integrate video analytics into their workflows without managing model infrastructure.
image: https://qortex.ai/brand/social-card.png
layout: provider
modified: '2026-11-24'
name: Qortex
nav: Providers
network: true
overview: 'Qortex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Intelligence, Artificial Intelligence, Advertising, and Analytics.


  Qortex''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qortex Domain Security
  slug: qortex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qortex-ai
tags:
- Company
- Video Intelligence
- Artificial Intelligence
- Advertising
- Analytics
website: https://www.qortex.ai
---
