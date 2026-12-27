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
- description: API for integrating with BigBlueButton virtual classroom platform
  name: BigBlueButton API
  slug: bigbluebutton-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bigbluebutton/vendors/bigbluebutton-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bigbluebutton-vendors.yml
- group: other
  href: https://artifacts.apis.io/bigbluebutton/hosts/bigbluebutton-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigbluebutton-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://bigbluebutton.org/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bigbluebutton.org/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bigbluebutton
- group: start
  title: ''
  type: DeveloperPortal
  url: https://bigbluebutton.org/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bigbluebutton.org/
- group: auth
  href: https://artifacts.apis.io/bigbluebutton/security/bigbluebutton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigbluebutton-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bigbluebutton.org/
- group: other
  href: https://artifacts.apis.io/bigbluebutton/privacy/bigbluebutton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigbluebutton-privacy-policy.yml
created: '2026-10-26'
description: BigBlueButton is an open source virtual classroom software platform designed for online learning and education. It provides real‑time video, audio, screen sharing, breakout rooms, whiteboards, and integration with learning management systems. The project is community‑driven, freely available, and used by schools, universities, and enterprises worldwide to deliver interactive remote classes and webinars.
image: https://bigbluebutton.org/wp-content/uploads/2023/05/girl-smiling.webp
layout: provider
modified: '2026-10-26'
name: BigBlueButton
nav: Providers
network: true
overview: 'BigBlueButton is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Open Source, Video Conferencing, and E-Learning.


  BigBlueButton''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigbluebutton/bigbluebutton-2026-11-03T121711.png
security:
- kind: domain-security
  name: BigBlueButton Domain Security
  slug: bigbluebutton-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bigbluebutton
tags:
- Company
- Education
- Open Source
- Video Conferencing
- E-Learning
website: https://bigbluebutton.org/
---
