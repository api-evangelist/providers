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
- description: Explosion AI provides APIs for its AI platform, referenced in developer documentation.
  name: Explosion AI API
  slug: explosion-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/explosion-ai/hosts/explosion-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/explosion-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/explosion-ai/vendors/explosion-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/explosion-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://explosion.ai/_/topic/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ines
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/explosion/prodigy-pdf/releases/tag/v0.4.0
- group: company
  title: ''
  type: Blog
  url: https://explosion.ai/_/category/blog
- group: auth
  href: https://artifacts.apis.io/explosion-ai/security/explosion-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/explosion-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://explosion.ai/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on documented hosts.
  evidence:
  - status: 404
    url: https://explosion.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Explosion AI provides developer tools, consulting, and open-source libraries for natural language processing, machine learning, and AI. Their offerings include the spaCy library, Prodigy annotation tool, Ellf data platform, and Thinc deep learning library, serving industries such as finance, biomedical, media, and legal. They host events, publish research, and maintain a blog covering AI advancements and open-source community initiatives.
image: https://explosion.ai/social.jpg
layout: provider
modified: '2026-12-01'
name: Explosion AI
nav: Providers
network: true
overview: 'Explosion AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Natural Language Processing, Open Source, and Consulting.


  Explosion AI''s developer surface includes changelog, engineering blog, and 6 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 8.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Explosion AI Domain Security
  slug: explosion-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: explosion-ai
tags:
- Company
- Artificial Intelligence
- Natural Language Processing
- Open Source
- Consulting
website: https://explosion.ai/
---
