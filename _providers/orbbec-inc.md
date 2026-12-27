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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Orbbec store services
  name: Orbbec Store GraphQL API
  slug: orbbec-store-graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/orbbec-inc/security/orbbec-inc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orbbec-inc-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/orbbec-inc/llms/orbbec-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbbec-inc-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbbec-inc/well-known/orbbec-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbbec-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbbec-inc/hosts/orbbec-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbbec-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbbec-inc/vendors/orbbec-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbbec-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/orbbec-inc/packages/orbbec-inc-packages.yml
  title: ''
  type: SDKs
  url: packages/orbbec-inc-packages.yml
- group: build
  href: https://artifacts.apis.io/orbbec-inc/packages/orbbec-inc-packages.yml
  title: ''
  type: Packages
  url: packages/orbbec-inc-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orbbec.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orbbec.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.orbbec.com/news/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.orbbec.com/developers/astra-sdk/
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/orbbec/OrbbecSDK/releases
- group: company
  title: ''
  type: Blog
  url: https://www.orbbec.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.orbbec.com/documentation/Physis Series Documentation/Physis 257g & Physis 157g Quick Start Guide
- group: docs
  title: ''
  type: Documentation
  url: https://doc.orbbec.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orbbec
- group: auth
  href: https://artifacts.apis.io/orbbec-inc/security/orbbec-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orbbec-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orbbec-inc/security/orbbec-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbbec-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbbec.com
created: '2026-12-14'
description: Orbbec Inc is a leading provider of 3D vision solutions for robotics, automation and industry. The company delivers full‑stack depth sensing hardware and software, enabling developers to integrate AI‑powered perception into a wide range of applications such as drones, service robots, and smart manufacturing systems. Their products include depth cameras, SDKs, and cloud services that support real‑time point cloud processing and advanced analytics.
image: https://new-orbbec3d-s3.s3.amazonaws.com/wp-content/uploads/2024/10/21092809/orbbeclogo2024.png
layout: provider
modified: '2026-12-14'
name: Orbbec Inc
nav: Providers
network: true
overview: 'Orbbec Inc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Vision, Robotics, Artificial Intelligence, and Depth Sensing.


  Orbbec Inc''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 22.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbbec Inc Domain Security
  slug: orbbec-inc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Orbbec Inc Vulnerability Disclosure
  slug: orbbec-inc-vulnerability-disclosure
  summary_line: no policy recorded
slug: orbbec-inc
tags:
- Company
- 3D Vision
- Robotics
- Artificial Intelligence
- Depth Sensing
website: https://orbbec.com
---
