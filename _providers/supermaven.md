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
- group: auth
  href: https://artifacts.apis.io/supermaven/security/supermaven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermaven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supermaven.com
- group: commercial
  title: ''
  type: Pricing
  url: https://supermaven.com/pricing
- group: other
  title: ''
  type: Download
  url: https://supermaven.com/download
- group: company
  title: ''
  type: Blog
  url: https://supermaven.com/blog
- group: company
  title: ''
  type: About
  url: https://supermaven.com/about
- group: start
  title: ''
  type: Login
  url: https://supermaven.com/login
- group: other
  title: ''
  type: Announcement
  url: https://supermaven.com/blog/supermaven-joins-cursor
- group: other
  title: ''
  type: Sunset
  url: https://supermaven.com/blog/sunsetting-supermaven
- group: build
  title: ''
  type: GitHub
  url: https://github.com/supermaven-inc
- group: build
  title: ''
  type: NeovimPlugin
  url: https://github.com/supermaven-inc/supermaven-nvim
- group: other
  title: ''
  type: Acquirer
  url: https://www.cursor.com
- group: operate
  href: https://artifacts.apis.io/supermaven/deprecation/supermaven-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/supermaven-deprecation-policy.yml
created: '2026-05-25'
description: 'Supermaven was an AI code completion tool founded by Jacob Jackson (previously co-founder of Tabnine) and known for shipping the first code completion product with a 1,000,000-token context window — over thirty times the context of contemporary copilots — backed by the in-house Babble model and roughly 250 ms response latency. Supermaven delivered plugins for VS Code, JetBrains IDEs, and Neovim, plus a chat surface that proxied GPT-4o, Claude 3.5 Sonnet, and GPT-4 alongside inline completions, style adaptation, and codebase-aware suggestions. Anysphere — the company behind the Cursor AI code editor — acquired Supermaven on 12 November 2024 to power Cursor''s next-generation Tab model, and on 21 November 2025 Supermaven was formally sunset: subscribers received prorated refunds, agent/chat features were retired, VS Code users were migrated to Cursor, and free autocomplete inference continues for existing JetBrains and Neovim users for the foreseeable future. There is no public
  developer API, OpenAPI spec, or SDK — Supermaven shipped as an IDE plugin product, and its long-context completion technology now lives inside Cursor.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/supermaven.png
layout: provider
modified: '2026-05-25'
name: Supermaven
nav: Providers
network: true
overview: 'Supermaven is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Code Completion, Developer Tools, IDE Plugins, and Long Context.


  Supermaven''s developer surface includes pricing, engineering blog, GitHub presence, and 10 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 9.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supermaven/supermaven-2026-06-20T194718.png
security:
- kind: domain-security
  name: Supermaven Domain Security
  slug: supermaven-domain-security
  summary_line: TLSv1.3 · DMARC
slug: supermaven
tags:
- Artificial Intelligence
- Code Completion
- Developer Tools
- IDE Plugins
- Long Context
- Foundation Models
- Babble
- Autocomplete
- VS Code
- JetBrains
- Neovim
- Cursor
- Acquired
website: https://supermaven.com
---
