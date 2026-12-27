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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/genesis-ai-company/hosts/genesis-ai-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesis-ai-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/genesis-ai-company/vendors/genesis-ai-company-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesis-ai-company-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.genesis.ai/news
- group: auth
  href: https://artifacts.apis.io/genesis-ai-company/security/genesis-ai-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesis-ai-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genesis-ai.company
- group: company
  title: ''
  type: Blog
  url: https://www.genesis.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genesis.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.genesis.ai/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://genesis-ai.company
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Genesis AI is a forward‑looking artificial intelligence startup building a platform that enables developers and enterprises to integrate advanced generative AI capabilities into their products. The company focuses on customizable large‑language models, AI‑driven data pipelines, and a suite of APIs for content generation, summarization, and workflow automation. Founded in 2023 and backed by Northzone, Genesis AI aims to democratize AI access while maintaining strong privacy and security standards for its users.
layout: provider
modified: '2026-10-26'
name: Genesis Ai
nav: Providers
network: true
overview: 'Genesis Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Startups, Generative AI, and Platform.


  Genesis Ai''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 17.9
      score: 6.6
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesis-ai-company/genesis-ai-company-2026-11-03T132554.png
security:
- kind: domain-security
  name: Genesis Ai Domain Security
  slug: genesis-ai-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genesis-ai-company
tags:
- Company
- Artificial Intelligence
- Startups
- Generative AI
- Platform
website: https://genesis-ai.company
---
