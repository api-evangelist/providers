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
- group: agent
  href: https://artifacts.apis.io/livecontrol/llms/livecontrol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livecontrol-llms.txt
- group: other
  href: https://artifacts.apis.io/livecontrol/hosts/livecontrol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livecontrol-hosts.yml
- group: other
  href: https://artifacts.apis.io/livecontrol/vendors/livecontrol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livecontrol-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livecontrol.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livecontrol.io/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.livecontrol.io/pricing-plan/
- group: company
  title: ''
  type: Blog
  url: https://blog.livecontrol.io/
- group: auth
  href: https://artifacts.apis.io/livecontrol/security/livecontrol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livecontrol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.livecontrol.io/
- group: commercial
  href: https://artifacts.apis.io/livecontrol/terms/livecontrol-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/livecontrol-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/livecontrol/privacy/livecontrol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livecontrol-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/livecontrol/eligibility/livecontrol-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/livecontrol-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/livecontrol/data-license/livecontrol-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/livecontrol-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://dashboard.livecontrol.io/mcp
  - status: 200
    url: https://www.livecontrol.io/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: LiveControl provides remote live video production services, enabling organizations to stream events such as worship services, conferences, education sessions, and funerals without on‑site crews. Their platform includes hardware encoders, remote videographers, multi‑camera switching, analytics, and a branded web player, supporting thousands of events annually across various industries.
image: https://storage.googleapis.com/livecontrol-quotes.firebasestorage.app/website/assets/images/61b09e0266c7327d9ad5104a_ogplc.webp
layout: provider
modified: '2026-10-25'
name: LiveControl
nav: Providers
network: true
overview: 'LiveControl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Streaming, Remote Production, Live Events, and Software-as-a-Service.


  LiveControl''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livecontrol/livecontrol-2026-11-03T134936.png
security:
- kind: domain-security
  name: LiveControl Domain Security
  slug: livecontrol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livecontrol
tags:
- Video
- Streaming
- Remote Production
- Live Events
- Software-as-a-Service
website: https://www.livecontrol.io/
---
