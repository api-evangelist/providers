---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
- description: Memol provides AI‑assisted note‑taking features accessible via its web platform. The documentation is available at the Getting Started page.
  name: Memol API
  slug: memol-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/memol-app/plans/memol-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memol-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/memol-app/llms/memol-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memol-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/memol-app/well-known/memol-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memol-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/memol-app/hosts/memol-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memol-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/memol-app/vendors/memol-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memol-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://memol.app/ja/help
- group: commercial
  title: ''
  type: Pricing
  url: https://memol.app/ja/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://memol.app/ja/help/getting-started
- group: auth
  href: https://artifacts.apis.io/memol-app/security/memol-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memol-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memol.app/
- group: company
  title: ''
  type: Blog
  url: https://memol.app/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memol.app/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memol.app/en/privacy
created: '2026-11-18'
description: Memol is an AI‑powered note‑taking and knowledge‑sharing platform for teams. It offers AI‑assisted organization, search, and summarization of notes, with features like task management, tagging, and real‑time collaboration. Users can capture text, voice, and images, and the AI helps surface relevant information and generate summaries. The service provides free plans for up to five members and paid tiers for larger teams, targeting businesses, educators, and creators. Memol emphasizes privacy, data ownership, and integrates with AI assistants via MCP.
image: https://memol.app/og-image.png
layout: provider
modified: '2026-11-18'
name: Memol
nav: Providers
network: true
overview: 'Memol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Notes, AI Assistant, Knowledge Management, Task Management, and Migration.


  Memol''s developer surface includes support, pricing, getting-started guide, engineering blog, and 9 more developer resources.'
plans:
- name: Memol Plans Pricing
  plan_count: 1
  slug: memol-app-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.27
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memol-app/memol-app-2026-12-08T230720.png
security:
- kind: domain-security
  name: Memol Domain Security
  slug: memol-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memol-app
tags:
- Notes
- AI Assistant
- Knowledge Management
- Task Management
- Migration
website: https://memol.app/
---
