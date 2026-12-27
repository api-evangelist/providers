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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/orbbec/security/orbbec-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orbbec-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/orbbec/llms/orbbec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbbec-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbbec/well-known/orbbec-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbbec-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbbec/hosts/orbbec-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbbec-hosts.yml
- group: build
  href: https://artifacts.apis.io/orbbec/packages/orbbec-packages.yml
  title: ''
  type: SDKs
  url: packages/orbbec-packages.yml
- group: build
  href: https://artifacts.apis.io/orbbec/packages/orbbec-packages.yml
  title: ''
  type: Packages
  url: packages/orbbec-packages.yml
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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orbbec
- group: auth
  href: https://artifacts.apis.io/orbbec/security/orbbec-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orbbec-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orbbec/security/orbbec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbbec-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orbbec.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.orbbec.com/resources/
coverage:
  checked: '2026-12-17'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.orbbec.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Orbbec is a leading provider of 3D vision cameras and AI vision solutions for robotics, logistics, healthtech, and other industries. Founded in 2013 and IPO‑listed in 2022, Orbbec offers a range of stereo, TOF, and structured‑light cameras, along with SDKs and cloud services to enable robot‑free data collection and AI‑driven applications.
image: https://new-orbbec3d-s3.s3.amazonaws.com/wp-content/uploads/2024/10/21092809/orbbeclogo2024.png
layout: provider
modified: '2026-12-17'
name: Orbbec
nav: Providers
network: true
overview: 'Orbbec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Vision, Robotics, Artificial Intelligence, and Sensors.


  Orbbec''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbbec Domain Security
  slug: orbbec-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Orbbec Vulnerability Disclosure
  slug: orbbec-vulnerability-disclosure
  summary_line: no policy recorded
slug: orbbec
tags:
- Company
- 3D Vision
- Robotics
- Artificial Intelligence
- Sensors
website: https://www.orbbec.com
---
