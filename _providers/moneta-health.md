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
- description: API for Moneta Health services as described on the developer portal.
  name: Moneta Health API
  slug: moneta-health-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/moneta-health/hosts/moneta-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneta-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneta-health/vendors/moneta-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneta-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/moneta-health/security/moneta-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneta-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moneta.health
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.moneta.health/providers
- group: docs
  title: ''
  type: Documentation
  url: https://www.moneta.health/about
- group: docs
  title: ''
  type: APIReference
  url: https://www.moneta.health/about
- group: start
  title: ''
  type: GettingStarted
  url: https://try.moneta.health/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.moneta.health/resources
- group: company
  title: ''
  type: Blog
  url: https://www.moneta.health/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monetahealth.notion.site/MONETA-HEALTH-TERMS-OF-USE-38461b64ec1d4087a85425d8adfb9b55
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monetahealth.notion.site/MONETA-HEALTH-WEBSITE-PRIVACY-POLICY-0e546ea973cc488e9a35c61534488993
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moneta.health/locations
created: '2026-10-24'
description: Moneta Health provides an at‑home memory rehabilitation program delivered via phone and video. It offers personalized cognitive therapy to improve memory, focus, and daily functioning for patients with mild cognitive impairment. Backed by True Ventures, the service is covered by insurance in several U.S. states and aims to make brain health care accessible remotely.
image: https://www.moneta.health/favicon/og.png
layout: provider
modified: '2026-10-24'
name: Moneta Health
nav: Providers
network: true
overview: 'Moneta Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Memory, Telehealth, Cognitive Rehabilitation, and At-Home Care.


  Moneta Health''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 19.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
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
screenshot: https://apis.io/screenshots/moneta-health/moneta-health-2026-11-03T135825.png
security:
- kind: domain-security
  name: Moneta Health Domain Security
  slug: moneta-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moneta-health
tags:
- Health
- Memory
- Telehealth
- Cognitive Rehabilitation
- At-Home Care
website: https://www.moneta.health
---
