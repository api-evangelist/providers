---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/kenerateai/plans/kenerateai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kenerateai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kenerateai/conformance/kenerateai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kenerateai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kenerateai/llms/kenerateai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kenerateai-llms.txt
- group: agent
  href: https://artifacts.apis.io/kenerateai/well-known/kenerateai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kenerateai-well-known.yml
- group: other
  href: https://artifacts.apis.io/kenerateai/hosts/kenerateai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kenerateai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kenerateai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kenerateai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://kenerateai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://kenerateai.com/login
- group: company
  title: ''
  type: Blog
  url: https://kenerateai.com/blog/ai-twerk-dance-video-prompts-guide
- group: auth
  href: https://artifacts.apis.io/kenerateai/security/kenerateai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kenerateai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kenerateai.com
- group: commercial
  href: https://artifacts.apis.io/kenerateai/terms/kenerateai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kenerateai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kenerateai/privacy/kenerateai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kenerateai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kenerateai/eligibility/kenerateai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kenerateai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kenerateai/data-license/kenerateai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kenerateai-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://kenerateai.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: 'About Kenerate AI: the AI image, video, music, voice and 3D studio at kenerateai.com, built by a self‑funded team in Darbhanga, India. 200+ models; credits never expire.'
image: https://storage.kenerateai.com/seo/home/hero-2-v1.webp
layout: provider
modified: '2026-10-17'
name: Kenerate AI
nav: Providers
network: true
overview: 'Kenerate AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Generation, Image Editing, Video Generation, Audio Generation, and 3D Content.


  Kenerate AI''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Kenerate AI Plans Pricing
  plan_count: 6
  slug: kenerateai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 17.9
      score: 19.8
      weight: 0.15
    base: 22.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kenerateai/kenerateai-2026-11-03T134359.png
security:
- kind: domain-security
  name: Kenerate AI Domain Security
  slug: kenerateai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kenerateai
tags:
- AI Generation
- Image Editing
- Video Generation
- Audio Generation
- 3D Content
- Creative Tools
website: https://kenerateai.com
---
