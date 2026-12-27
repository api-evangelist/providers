---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: AI music generation API providing endpoints to create songs from text, lyrics, or ideas.
  name: Aimusicgen API
  slug: aimusicgen-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aimusicgen-app/plans/aimusicgen-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimusicgen-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aimusicgen-app/llms/aimusicgen-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimusicgen-app-llms.txt
- group: other
  href: https://artifacts.apis.io/aimusicgen-app/hosts/aimusicgen-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimusicgen-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimusicgen-app/vendors/aimusicgen-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimusicgen-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimusicgen.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimusicgen.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://aimusicgen.app/pricing
- group: auth
  href: https://artifacts.apis.io/aimusicgen-app/security/aimusicgen-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimusicgen-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimusicgen.app/
- group: commercial
  href: https://artifacts.apis.io/aimusicgen-app/terms/aimusicgen-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimusicgen-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimusicgen-app/privacy/aimusicgen-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimusicgen-app-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/aimusicgen-app/data-license/aimusicgen-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aimusicgen-app-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be found on the API host.
  evidence:
  - status: 0
    url: https://api.aimusicgen.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Aimusicgen provides a free AI-powered music generation service that transforms text descriptions, lyrics, or ideas into fully produced songs with vocals or instrumentals. Users can select styles, customize arrangements, and download the generated tracks. The platform offers tools such as AI Song Cover, Lyrics Generator, and AI Music Maker, catering to creators, marketers, and developers seeking quick audio content. Aimusicgen operates as a SaaS solution with a free tier and paid plans for higher credit usage.
image: https://aimusicgen.app/og-music.png
layout: provider
modified: '2026-11-01'
name: Aimusicgen
nav: Providers
network: true
overview: 'Aimusicgen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music, Software-as-a-Service, Generation, and Free.


  Aimusicgen''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Aimusicgen Plans Pricing
  plan_count: 4
  slug: aimusicgen-app-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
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
  previous_composite: 17.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aimusicgen Domain Security
  slug: aimusicgen-app-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: aimusicgen-app
tags:
- Artificial Intelligence
- Music
- Software-as-a-Service
- Generation
- Free
website: https://aimusicgen.app/
---
