---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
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
- group: auth
  href: https://artifacts.apis.io/homethrive/security/homethrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homethrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://homethrive.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/homethrive-inc
- group: company
  title: ''
  type: Blog
  url: https://homethrive.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://homethrive.com/eligible-members/
created: '2026-07-03'
description: Homethrive is a technology-enabled caregiving-support benefit sold to employers, health plans, financial institutions, ancillary insurers, brokers, and platform partners. It pairs a digital assistant (Homethrive Dari) with human Care Guides to help family caregivers navigate backup care, aging, complex health, estate planning, and loss for their loved ones. Homethrive is a B2B2C member platform - it is delivered to covered members through their employer or health plan, not as a self-serve product. There is no public or partner developer API, API reference, or developer portal. Customer integration is handled during enterprise onboarding via an eligibility-file specification (typically SFTP/CSV batch files) and Single Sign-On (SSO), with utilization and engagement data returned to the sponsor - all arranged through implementation, not a documented self-service API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homethrive.png
layout: provider
modified: '2026-07-03'
name: Homethrive
nav: Providers
network: true
overview: 'Homethrive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Caregiving, Family Caregivers, Employee Benefits, Health Plans, and Elder Care.


  Homethrive''s developer surface includes engineering blog, signup flow, and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.99
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homethrive/homethrive-2026-07-25T221345.png
security:
- kind: domain-security
  name: Homethrive Domain Security
  slug: homethrive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homethrive
tags:
- Caregiving
- Family Caregivers
- Employee Benefits
- Health Plans
- Elder Care
- Back-Up Care
- Caregiver Support
- Digital Health
- B2B2C
website: https://homethrive.com
---
