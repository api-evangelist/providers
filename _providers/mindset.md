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
  href: https://artifacts.apis.io/mindset/security/mindset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindset-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getmindset.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.getmindset.com/pages/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://mindsetdive.zendesk.com/hc/en-us/requests/new
- group: start
  title: ''
  type: Login
  url: https://api.getmindset.com/login
- group: other
  href: https://artifacts.apis.io/mindset/privacy/mindset-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mindset-privacy-policy.yml
created: '2026-07-17'
description: Mindset is a mobile self-care and wellness application by DIVE Studios that pairs audio content from celebrity artists and musicians with expert-led mental health resources. Features include Celebrity Mindsets audio collections, a five-minute Daily Check-In routine, Daily Reflections community sharing, licensed-professional advice, and daily quotes, delivered on iOS and Android with a 50,000+ member Discord community. Mindset operates a private, login-gated mobile backend at api.getmindset.com behind Google OAuth; no public developer API, documentation, SDKs, or well-known discovery surface is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindset.png
layout: provider
modified: '2026-07-20'
name: Mindset
nav: Providers
network: true
overview: 'Mindset is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, Mental Health, Self-Care, and Audio.


  Mindset''s developer surface includes support and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mindset/mindset-2026-08-07T172937.png
security:
- kind: domain-security
  name: Mindset Domain Security
  slug: mindset-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mindset
tags:
- Company
- Wellness
- Mental Health
- Self-Care
- Audio
- Consumer
- Mobile App
website: https://www.getmindset.com
---
