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
- group: company
  title: ''
  type: Website
  url: https://www.drivenets.com/
- group: company
  title: ''
  type: Blog
  url: https://drivenets.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://drivenets.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://drivenets.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/drivenets
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drivenets.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drivenets.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/drivenets/packages/drivenets-packages.yml
  title: ''
  type: Packages
  url: packages/drivenets-packages.yml
- group: build
  href: https://artifacts.apis.io/drivenets/packages/drivenets-packages.yml
  title: ''
  type: SDKs
  url: packages/drivenets-packages.yml
- group: auth
  href: https://artifacts.apis.io/drivenets/security/drivenets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drivenets-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/drivenets/terms/drivenets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/drivenets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/drivenets/privacy/drivenets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/drivenets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/drivenets/eligibility/drivenets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/drivenets-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/drivenets/data-license/drivenets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/drivenets-data-license.yml
created: '2026-07-17'
description: DriveNets is a networking software company that applies the disaggregated cloud model to telco-grade and AI networking. Its DriveNets Network Cloud runs DNOS, a cloud-native distributed network operating system, across shared white-box hardware to serve core, aggregation, access, peering, DCI, and AI-fabric use cases. The Network Cloud AI fabric delivers Ethernet-based GPU-cluster interconnect positioned as an alternative to InfiniBand. Founded in 2015, DriveNets powers disaggregated backbones for operators including AT&T, Comcast, Orange, and KDDI. Device management is exposed programmatically via NETCONF/gNMI over OpenConfig and DriveNets YANG models, with a first-party drivenets.dnos Ansible collection for automation; there is no public REST API.
image: https://avatars.githubusercontent.com/u/16275587?v=4
layout: provider
modified: '2026-07-18'
name: DriveNets
nav: Providers
network: true
overview: 'DriveNets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Networking, Network Operating System, and Network Automation.


  DriveNets'' developer surface includes engineering blog, documentation, support, and 11 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.89
      facet: regulatory
      mean: 20.4
      score: 7.8
      weight: 0.15
    base: 16.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drivenets/drivenets-2026-07-25T212414.png
security:
- kind: domain-security
  name: DriveNets Domain Security
  slug: drivenets-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: drivenets
tags:
- Company
- Artificial Intelligence
- Networking
- Network Operating System
- Network Automation
- Disaggregated Networking
- Cloud Networking
- AI Fabric
- Telecommunications
- NETCONF
website: https://www.drivenets.com/
---
