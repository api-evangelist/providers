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
- description: API for managing Zymbit edge devices and services
  name: Zymbit API
  slug: zymbit-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/zymbit/changelog/zymbit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zymbit-changelog.yml
- group: agent
  href: https://artifacts.apis.io/zymbit/llms/zymbit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zymbit-llms.txt
- group: agent
  href: https://artifacts.apis.io/zymbit/well-known/zymbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zymbit-well-known.yml
- group: other
  href: https://artifacts.apis.io/zymbit/hosts/zymbit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zymbit-hosts.yml
- group: other
  href: https://artifacts.apis.io/zymbit/vendors/zymbit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zymbit-vendors.yml
- group: build
  href: https://artifacts.apis.io/zymbit/packages/zymbit-packages.yml
  title: ''
  type: SDKs
  url: packages/zymbit-packages.yml
- group: build
  href: https://artifacts.apis.io/zymbit/packages/zymbit-packages.yml
  title: ''
  type: Packages
  url: packages/zymbit-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zymbit.com/bootware/1.3.0/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zymbit
- group: auth
  href: https://artifacts.apis.io/zymbit/security/zymbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zymbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zymbit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zymbit.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zymbit.com/quickstart/api/
- group: company
  title: ''
  type: Blog
  url: https://www.zymbit.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zymbit.com/terms-and-conditions-of-sale-general/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zymbit.com/privacy-policy/
created: '2026-12-25'
description: Zymbit provides a US‑made resilient edge compute stack that secures, updates, and recovers unattended Linux devices at scale. Their hardware‑enforced security modules, bootware, and HSMs enable zero‑trust edge deployments, supporting AI model protection, secure boot, encrypted filesystems, and automated rollback. Zymbit’s solutions target industrial IoT, edge AI, and critical infrastructure, offering APIs for integration, compliance with standards like NIS2, and a developer‑friendly platform for managing device lifecycles.
image: https://www.zymbit.com/wp-content/uploads/2017/09/cropped-Zymbit-Logo-Only.png
layout: provider
modified: '2026-12-25'
name: Zymbit
nav: Providers
network: true
overview: 'Zymbit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Edge Computing, Hardware Security, IoT, and Secure Boot.


  Zymbit''s developer surface includes changelog, getting-started guide, documentation, API reference, engineering blog, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zymbit Domain Security
  slug: zymbit-domain-security
  summary_line: TLSv1.3
slug: zymbit
tags:
- Edge Computing
- Hardware Security
- IoT
- Secure Boot
website: https://www.zymbit.com/
---
