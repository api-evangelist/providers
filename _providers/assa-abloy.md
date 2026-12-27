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
- group: agent
  href: https://artifacts.apis.io/assa-abloy/llms/assa-abloy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assa-abloy-llms.txt
- group: other
  href: https://artifacts.apis.io/assa-abloy/hosts/assa-abloy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assa-abloy-hosts.yml
- group: other
  href: https://artifacts.apis.io/assa-abloy/vendors/assa-abloy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assa-abloy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assaabloy.com/be/fr/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assaabloy.com/ng/en/privacy-center
- group: company
  title: ''
  type: Newsroom
  url: https://www.assaabloy.com/be/fr/stories/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.assaabloy.com/be/fr/solutions/topics/bim-specification/openings-studio/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.assaabloy.com/be/fr/service/downloads/documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ASSAABLOY
- group: auth
  href: https://artifacts.apis.io/assa-abloy/security/assa-abloy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assa-abloy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assaabloy.com/
- group: commercial
  href: https://artifacts.apis.io/assa-abloy/terms/assa-abloy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/assa-abloy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/assa-abloy/eligibility/assa-abloy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/assa-abloy-eligibility.yml
coverage:
  checked: '2026-10-15'
  detail: Documentation pages are rendered via JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.assaabloy.com/be/fr/service/downloads/documentation
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Assa Abloy is a global leader in access solutions, providing a wide range of electronic and mechanical locking systems, door automation, and identity management products. The company serves billions of users worldwide across sectors such as commercial buildings, residential properties, transportation, and healthcare. Through its extensive portfolio of brands, Assa Abloy delivers innovative security technologies that enhance safety and convenience, supporting digital transformation and smart building initiatives.
image: https://gw-assets.assaabloy.com/is/image/assaabloy/ASSA-ABLOY-entry-door-systems-1
layout: provider
modified: '2026-10-14'
name: Assa Abloy
nav: Providers
network: true
overview: 'Assa Abloy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Access Control, IoT, and Smart Buildings.


  Assa Abloy''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 14.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assa-abloy/assa-abloy-2026-11-03T121220.png
security:
- kind: domain-security
  name: Assa Abloy Domain Security
  slug: assa-abloy-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: assa-abloy
tags:
- Company
- Security
- Access Control
- IoT
- Smart Buildings
website: https://assaabloy.com/
---
