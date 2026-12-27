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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/stasis/plans/stasis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stasis-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/stasis/hosts/stasis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stasis-hosts.yml
- group: other
  href: https://artifacts.apis.io/stasis/vendors/stasis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stasis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stasis/security/stasis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stasis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wearstasis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wearstasis.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wearstasis.com/terms.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wearstasis.com/checkout.html
- group: operate
  title: ''
  type: Support
  url: https://www.wearstasis.com/contact.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wearstasis.com/privacy.html
coverage:
  checked: '2026-12-23'
  detail: wearstasis.com is a consumer storefront for eye-tracking smart glasses whose sitemap lists only home, checkout, contact, research, refunds, privacy and terms; /docs, /developers and /api 404, llms.txt 404, and no GitHub org, SDK or marketplace listing exists.
  evidence:
  - status: 200
    url: https://www.wearstasis.com/
  - status: 200
    url: https://www.wearstasis.com/sitemap.xml
  - status: 404
    url: https://www.wearstasis.com/docs
  - status: 404
    url: https://www.wearstasis.com/developers
  - status: 404
    url: https://www.wearstasis.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: STASIS makes smart glasses that track the wearer's eyes - blinks, squints and gaze - to estimate eye fatigue, cognitive load, focus and recovery, paired with a companion app (a free tier plus an optional Premium subscription). The Y Combinator-backed company sells HSA/FSA-eligible founding-member preorders to consumers and runs team pilots and enterprise programs for athletics, esports and military. It is positioned as a wellness device, not a medical device, and publishes no public developer API, SDK or machine-readable contract.
image: https://www.wearstasis.com/assets/img/apple-touch-icon.png
layout: provider
modified: '2026-12-23'
name: STASIS
nav: Providers
network: true
overview: 'STASIS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Glasses, Eye Tracking, Wellness, Sports Performance, and Military.


  STASIS''s developer surface includes pricing, support, and 8 more developer resources.'
plans:
- name: STASIS Plans Pricing
  plan_count: 3
  slug: stasis-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STASIS Domain Security
  slug: stasis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stasis
tags:
- Smart Glasses
- Eye Tracking
- Wellness
- Sports Performance
- Military
- Esports
- Health Monitoring
- Company
- Consumer Hardware
- Wearables
website: https://www.wearstasis.com/
---
