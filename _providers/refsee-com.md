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
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/refsee-com/changelog/refsee-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/refsee-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/refsee-com/llms/refsee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/refsee-com-llms.txt
- group: other
  href: https://artifacts.apis.io/refsee-com/hosts/refsee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/refsee-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/refsee-com/vendors/refsee-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/refsee-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://refsee.com/changelog
- group: auth
  href: https://artifacts.apis.io/refsee-com/security/refsee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refsee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://refsee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://refsee.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://refsee.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://refsee.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://refsee.com/docs?tab=terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://refsee.com/docs?tab=privacy
- group: operate
  title: ''
  type: Support
  url: https://refsee.com/faq
coverage:
  checked: '2026-11-23'
  detail: Documentation is HTML only and no OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://refsee.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Refsee provides AI‑powered visual search and creative tools for filmmakers and designers. Users can search video references by image content, generate AI images, videos, voices, and avatars, and organize moodboards to share visual direction. The platform offers a visual workspace that combines search, generation, and collaboration features to streamline creative pitching and storytelling.
image: https://refsee.com/og/refsee-v2.png
layout: provider
modified: '2026-11-22'
name: Refsee
nav: Providers
network: true
overview: 'Refsee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video References, AI Image, AI Video, AI Voices, and Moodboards.


  Refsee''s developer surface includes changelog, documentation, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Refsee Plans Pricing
  plan_count: 0
  slug: refsee-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 15.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Refsee Domain Security
  slug: refsee-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: refsee-com
tags:
- Video References
- AI Image
- AI Video
- AI Voices
- Moodboards
- Creative Pitch
- Search
- Portfolio
website: https://refsee.com/
---
