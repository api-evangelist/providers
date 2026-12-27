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
api_count: 1
apis:
- description: Affiliate marketing platform API documentation (no machine-readable spec discovered).
  name: Adludio API
  slug: adludio-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/adludio-com/vendors/adludio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adludio-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/adludio-com/hosts/adludio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adludio-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://permate.com/auth/partner/sign-up
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adludio.com/
- group: auth
  href: https://artifacts.apis.io/adludio-com/security/adludio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adludio-com-domain-security.yml
coverage:
  checked: '2026-12-07'
  detail: Docs are rendered via JavaScript with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://permate.com/affiliate-marketing/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Adludio is a mobile advertising technology company that provides a platform for delivering personalized video ads across mobile apps and websites. Their solutions focus on high‑impact, data‑driven ad experiences, leveraging AI to optimize creative performance and user engagement. The company works with brands and agencies to create immersive ad formats that integrate seamlessly into the mobile user journey, offering detailed analytics and real‑time reporting to maximize campaign ROI.
image: https://permate.com/wp-content/uploads/2024/10/Artboard-1-copy-5.jpg
layout: provider
modified: '2026-12-06'
name: Adludio
nav: Providers
network: true
overview: 'Adludio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Mobile, Video Ads, Artificial Intelligence, and Analytics.


  Adludio''s developer surface includes signup flow, documentation, and 3 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adludio-com/adludio-com-2026-12-08T091148.png
security:
- kind: domain-security
  name: Adludio Domain Security
  slug: adludio-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adludio-com
tags:
- Advertising
- Mobile
- Video Ads
- Artificial Intelligence
- Analytics
- Company
---
