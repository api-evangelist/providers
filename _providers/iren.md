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
- description: Iren provides APIs for energy data and device control, but no public machine‑readable contract was found.
  name: Iren API
  slug: iren-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/iren/security/iren-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/iren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iren/well-known/iren-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iren-security.txt
- group: agent
  href: https://artifacts.apis.io/iren/well-known/iren-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iren-well-known.yml
- group: other
  href: https://artifacts.apis.io/iren/hosts/iren-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iren-hosts.yml
- group: other
  href: https://artifacts.apis.io/iren/vendors/iren-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iren-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iren.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iren.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://iren.com/investors/news
- group: other
  title: ''
  type: Leadership
  url: https://iren.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://iren.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/iren/security/iren-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iren/security/iren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iren-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iren.com
created: '2026-12-13'
description: Iren is a technology company specializing in energy management solutions, offering a suite of APIs that enable developers to integrate real-time energy consumption data, predictive analytics, and automated control of smart devices. Their platform supports utilities, enterprises, and developers seeking to build applications that optimize energy usage, reduce costs, and promote sustainability across residential and commercial environments. The APIs provide access to device telemetry, usage forecasts, and control commands, all secured with industry‑standard authentication mechanisms.
image: https://iren.com/iren-og-image.webp
layout: provider
modified: '2026-12-13'
name: Iren
nav: Providers
network: true
overview: 'Iren is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, IoT, Analytics, and Sustainability.


  Iren''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 13.2
      score: 20.3
      weight: 0.15
    base: 11.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Iren Domain Security
  slug: iren-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Iren Vulnerability Disclosure
  slug: iren-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iren
tags:
- Energy
- IoT
- Analytics
- Sustainability
website: https://iren.com
---
