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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kerv.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kerv.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://kerv.ai/news/
- group: company
  title: ''
  type: Blog
  url: https://kerv.ai/blog/
- group: other
  href: https://artifacts.apis.io/kervinteractive/hosts/kervinteractive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kervinteractive-hosts.yml
- group: other
  href: https://artifacts.apis.io/kervinteractive/vendors/kervinteractive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kervinteractive-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kervinteractive/security/kervinteractive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kervinteractive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kerv.ai/
coverage:
  checked: '2026-12-19'
  detail: The provider's website https://kerv.ai/ returns HTML but no discoverable API specification.
  evidence:
  - status: 200
    url: https://kerv.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: KERV provides AI‑powered video technology that captures metadata from every video frame to identify contextual moments and transform them into interactive, shoppable brand experiences. It offers solutions for brands and agencies to create immersive advertising and for publishers and platforms to automate video monetization. The company serves leading brands, agencies, publishers and platforms seeking contextual, data‑driven video commerce.
image: https://kerv.ai/wp-content/uploads/2023/06/KERV-FeatMetaIMG-1.png
layout: provider
modified: '2026-12-05'
name: Kervinteractive
nav: Providers
network: true
overview: 'Kervinteractive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Video, Interactive Advertising, Video Monetization, Contextual Commerce, and Brand Experiences.


  Kervinteractive''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 17.9
      score: 10.7
      weight: 0.15
    base: 8.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.78
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kervinteractive/kervinteractive-2026-12-08T222637.png
security:
- kind: domain-security
  name: Kervinteractive Domain Security
  slug: kervinteractive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kervinteractive
tags:
- AI Video
- Interactive Advertising
- Video Monetization
- Contextual Commerce
- Brand Experiences
- Publishers
website: https://kerv.ai/
---
