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
  href: https://artifacts.apis.io/reface/security/reface-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reface-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reface.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reface.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reface.ai/terms
created: '2026-07-17'
description: Reface (NeoCortext, Inc.) is an AI-native consumer app studio best known for its flagship Reface face-swap and AI-avatar application, alongside a portfolio of generative media apps including Revive (photo animation), Restyle (AI photo and video filters), Ink AI (virtual tattoo try-on), BitePal (AI calorie tracking), Lightly (AI journaling), Letsy (virtual clothing try-on), and Memomet. Backed by a16z, Reface builds and distributes mobile-first generative AI experiences directly to consumers via the App Store and Google Play. As of this profile the company publishes no public developer API, SDK, or developer portal; its surface is consumer applications rather than a programmable platform. This APIs.json profile is a company lead in the API Evangelist network awaiting any future developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reface.png
layout: provider
modified: '2026-07-21'
name: Reface
nav: Providers
network: true
overview: Reface is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Face Swap, and Consumer App.
random_paper: 14
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 17.9
      score: 11.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reface/reface-2026-09-02T153220.png
security:
- kind: domain-security
  name: Reface Domain Security
  slug: reface-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reface
tags:
- Company
- Artificial Intelligence
- Generative AI
- Face Swap
- Consumer App
- Photo and Video
- Mobile
website: https://reface.ai
---
