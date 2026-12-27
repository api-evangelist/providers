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
  - '{''url'': ''https://skybiometry.com/documentation/'', ''status'': 302, ''note'': ''declared website redirects to https://neurotechnologycloud.com/ — a different registrable domain (skybiometry.com -> neurotechnologycloud.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SkyBiometry provides cloud‑based facial detection, recognition, and grouping APIs for developers to integrate biometric capabilities into applications, supporting image analysis, face attribute extrac
  name: SkyBiometry
  slug: skybiometry
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/skybiometry/plans/skybiometry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skybiometry-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/skybiometry/llms/skybiometry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skybiometry-llms.txt
- group: agent
  href: https://artifacts.apis.io/skybiometry/well-known/skybiometry-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skybiometry-well-known.yml
- group: other
  href: https://artifacts.apis.io/skybiometry/hosts/skybiometry-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skybiometry-hosts.yml
- group: build
  href: https://artifacts.apis.io/skybiometry/packages/skybiometry-packages.yml
  title: ''
  type: SDKs
  url: packages/skybiometry-packages.yml
- group: build
  href: https://artifacts.apis.io/skybiometry/packages/skybiometry-packages.yml
  title: ''
  type: Packages
  url: packages/skybiometry-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neurotechnologycloud.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://neurotechnologycloud.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SkyBiometry
- group: auth
  href: https://artifacts.apis.io/skybiometry/security/skybiometry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skybiometry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neurotechnologycloud.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://skybiometry.com/feed/
created: '2026-05-28'
description: SkyBiometry provides cloud‑based facial detection, recognition, and grouping APIs for developers to integrate biometric capabilities into applications, supporting image analysis, face attribute extraction, and large‑scale face clustering across diverse datasets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skybiometry.png
layout: provider
modified: '2026-05-28'
name: SkyBiometry
nav: Providers
network: true
overview: 'SkyBiometry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Machine Learning, Public APIs, Facial Recognition, Biometric APIs, and Image Analysis.


  SkyBiometry''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: SkyBiometry Plans Pricing
  plan_count: 23
  slug: skybiometry-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 17.9
      score: 10.3
      weight: 0.15
    base: 17.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.9
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 2.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skybiometry/skybiometry-2026-06-20T194013.png
security:
- kind: domain-security
  name: SkyBiometry Domain Security
  slug: skybiometry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skybiometry
tags:
- Machine Learning
- Public APIs
- Facial Recognition
- Biometric APIs
- Image Analysis
website: https://neurotechnologycloud.com/
---
