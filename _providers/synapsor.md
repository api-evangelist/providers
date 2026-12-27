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
  href: https://artifacts.apis.io/synapsor/security/synapsor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapsor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synapsor.com
- group: company
  title: ''
  type: Blog
  url: https://www.ottai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ottai.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ottai.com/policy/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ottai.com/policy/privacy-policy
- group: agent
  href: https://artifacts.apis.io/synapsor/well-known/synapsor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synapsor-well-known.yml
- group: agent
  href: https://artifacts.apis.io/synapsor/llms/synapsor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synapsor-llms.txt
created: '2026-07-17'
description: Synapsor (legal entity Ottai Technology (Wuxi) Co. Ltd.) is a Chinese medical-device company based in Wuxi, Jiangsu that develops AI-powered, medical-grade smart wearable devices. Its flagship product is the Ottai continuous glucose monitoring (CGM) system - a waterproof, calibration-free wearable sensor paired with a mobile app and AI assistant for 24/7 glucose tracking and diabetes management, sold in China and internationally via ottai.com. Investors include Qiming Venture Partners, Huatai Zijin Investment, Wuxi Industry Development Group, YuanBio Venture Capital, and Shunwei Capital. Synapsor publishes no public developer API, portal, or machine-readable API specifications as of July 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synapsor.png
layout: provider
modified: '2026-07-21'
name: Synapsor
nav: Providers
network: true
overview: 'Synapsor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Wearables, and Continuous Glucose Monitoring.


  Synapsor''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.56
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synapsor/synapsor-2026-09-02T161454.png
security:
- kind: domain-security
  name: Synapsor Domain Security
  slug: synapsor-domain-security
  summary_line: TLSv1.2
slug: synapsor
tags:
- Company
- Healthcare
- Medical Devices
- Wearables
- Continuous Glucose Monitoring
- Diabetes
- IoT
website: https://synapsor.com
---
