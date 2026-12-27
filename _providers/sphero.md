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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sphero.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://sphero.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sdk.sphero.com
- group: docs
  title: ''
  type: Documentation
  url: https://sdk.sphero.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sphero-inc
- group: operate
  title: ''
  type: Support
  url: https://help.sphero.com
- group: company
  title: ''
  type: Blog
  url: https://sphero.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sphero.com/pages/privacy
- group: build
  href: https://artifacts.apis.io/sphero/packages/sphero-packages.yml
  title: ''
  type: Packages
  url: packages/sphero-packages.yml
- group: build
  href: https://artifacts.apis.io/sphero/packages/sphero-packages.yml
  title: ''
  type: SDKs
  url: packages/sphero-packages.yml
- group: auth
  href: https://artifacts.apis.io/sphero/security/sphero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sphero-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sphero/llms/sphero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sphero-llms.txt
- group: other
  href: https://artifacts.apis.io/sphero/privacy/sphero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sphero-privacy-policy.yml
created: '2026-07-17'
description: Sphero designs programmable robots and STEAM (science, technology, engineering, arts and math) learning tools for K-12 education. Its product line spans indi, Mini, Snap, BOLT+, littleBits, RVR+ and Blueprint robots, paired with standards-aligned curriculum (NGSS, CSTA, ISTE) delivered through Sphero Central. For developers and educators, Sphero publishes a public robot-control SDK (sdk.sphero.com) that programs Sphero RVR+ / RVR robots from development boards — Raspberry Pi, micro:bit and Arduino — using Python, Node.js/TypeScript and C++. Sphero exposes robot-control SDKs and a locally-run Node.js RESTful interface rather than a hosted public web API. This profile is maintained by API Evangelist as part of the APIs.io network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sphero.png
layout: provider
modified: '2026-10-06'
name: Sphero
nav: Providers
network: true
overview: 'Sphero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Robotics, Education, and STEAM.


  Sphero''s developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 15.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sphero/sphero-2026-09-02T160418.png
security:
- kind: domain-security
  name: Sphero Domain Security
  slug: sphero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sphero
tags:
- Company
- Hardware
- Robotics
- Education
- STEAM
- SDK
- Robots
- EdTech
website: https://sphero.com
---
