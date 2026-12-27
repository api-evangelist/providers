---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.kindredhealthcare.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.kindredhospitals.com/ — a different registrable domain (kindredhealthcare.com -> kindredhospitals.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/kindred-healthcare/security/kindred-healthcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kindred-healthcare-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kindred-healthcare
- group: company
  title: ''
  type: Website
  url: https://www.kindredhealthcare.com
- group: other
  title: ''
  type: SuccessorLifePoint
  url: https://www.lifepointhealth.net
- group: other
  title: ''
  type: SuccessorScionHealth
  url: https://www.scionhealth.com
- group: other
  title: ''
  type: KindredRehabServices
  url: https://www.kindredrehab.com
- group: company
  title: ''
  type: Careers
  url: https://careers.lifepointhealth.net
- group: company
  title: ''
  type: News
  url: https://www.lifepointhealth.net/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lifepointhealth.net/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lifepointhealth.net/terms-of-use
created: '2026-03-24'
description: Kindred Healthcare operated a nationwide network of long-term acute care hospitals and inpatient rehabilitation facilities. The Kindred name was retired after the 2021 merger with LifePoint Health, with the acute care facilities operating under the ScionHealth brand and rehabilitation facilities continuing as Kindred Hospital Rehabilitation Services. No public REST APIs or developer portal have been identified for the legacy Kindred Healthcare or its successor entities.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kindred-healthcare.png
layout: provider
modified: '2026-04-28'
name: Kindred Healthcare
nav: Providers
network: true
overview: 'Kindred Healthcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Acute Care, Healthcare, Hospitals, LifePoint Health, and Long-Term Care.


  Kindred Healthcare''s developer surface includes product news and 9 more developer resources.'
press:
- date: ''
  title: El Camino Health
  url: https://www.facebook.com/elcaminohealth/posts/we-are-pleased-to-announce-that-we-have-entered-a-joint-venture-with-kindred-hea/4994182960610135/
- date: ''
  title: BIONIK Laboratories Announces Multi-Year Purchase ...
  url: https://www.prnewswire.com/news-releases/bionik-laboratories-announces-multi-year-purchase-agreement-and-ongoing-relationship-with-kindred-hospital-rehabilitation-services-for-inmotion-arm-robotic-systems-300767332.html
- date: ''
  title: Kindred Healthcare Improves Care Access with a Digitized ...
  url: https://www.ntst.com/company/news/news-release-kindred-healthcare-improves-care-access-with-a-digitized-front-door
- date: ''
  title: Kindred Hospital Expands EksoGT Pilot to Enhance Stroke Rehab ...
  url: https://rehabpub.com/conditions/kindred-hospital-expands-eksogt-pilot-enhance-stroke-rehab/
- date: ''
  title: Anchor Health Properties Engaged to Develop Tampa ...
  url: https://www.tgh.org/news/tgh-press-releases/2020/october/anchor-health-properties-engaged-to-develop-tampa-general-hospital-and-kindred-healthcares-first
random_paper: 23
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kindred-healthcare/kindred-healthcare-2026-06-20T184042.png
security:
- kind: domain-security
  name: Kindred Healthcare Domain Security
  slug: kindred-healthcare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kindred-healthcare
tags:
- Acute Care
- Healthcare
- Hospitals
- LifePoint Health
- Long-Term Care
- Rehabilitation
- Scion Health
- Fortune 500
website: https://www.kindredhealthcare.com
---
