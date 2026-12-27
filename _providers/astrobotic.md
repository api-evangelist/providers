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
- group: auth
  href: https://artifacts.apis.io/astrobotic/security/astrobotic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrobotic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astrobotic.com/
- group: company
  title: ''
  type: Blog
  url: https://www.astrobotic.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.astrobotic.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.astrobotic.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astrobotic.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astrobotic.com/lunar-delivery/send-to-the-moon/terms-and-conditions/
- group: company
  title: ''
  type: Careers
  url: https://www.astrobotic.com/company/careers/
- group: company
  title: ''
  type: PressKit
  url: https://www.astrobotic.com/press-kit/
- group: commercial
  href: https://artifacts.apis.io/astrobotic/terms/astrobotic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrobotic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrobotic/privacy/astrobotic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrobotic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrobotic/eligibility/astrobotic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrobotic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/astrobotic/data-license/astrobotic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astrobotic-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Astrobotic sells lunar delivery missions, landers, rovers and surface power hardware; its entire public web presence is a 27-page WordPress marketing site with no developer, docs or API section, and every contract-discovery probe (well-known, openapi, llms.txt, api/docs/developer subdomains) missed on both www.astrobotic.com and astrobotic.com.
  evidence:
  - status: 200
    url: https://www.astrobotic.com/
  - status: 404
    url: https://www.astrobotic.com/developers
  - status: 404
    url: https://www.astrobotic.com/openapi.json
  - status: 404
    url: https://www.astrobotic.com/.well-known/agent-card.json
  - status: 404
    url: https://www.astrobotic.com/.well-known/security.txt
  - status: 404
    url: https://www.astrobotic.com/llms.txt
  - status: 0
    url: https://api.astrobotic.com/
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Astrobotic Technology is a Pittsburgh-based space robotics company building lunar landers, rovers, and lunar surface infrastructure for NASA and commercial customers. Its product lines include the Peregrine and Griffin lunar landers, the CubeRover and Polaris rover families, LunaGrid lunar surface power, the Xodiac reusable suborbital rocket lander test platform, and spacecraft navigation, machine vision and computing systems. The company sells payload delivery to the Moon under NASA''s Commercial Lunar Payload Services (CLPS) program, alongside the consumer MoonBox service. Voyager Technologies completed its acquisition of Astrobotic on 13 July 2026 and the business now operates as Voyager Lunar Systems from its Pittsburgh headquarters. Astrobotic sells missions and hardware, not software: it publishes no public API, developer portal, SDK, or machine-readable specification.'
image: https://www.astrobotic.com/wp-content/uploads/2021/01/logo.png
layout: provider
modified: '2026-08-06'
name: Astrobotic
nav: Providers
network: true
overview: 'Astrobotic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Aerospace, Robotics, and Lunar Logistics.


  Astrobotic''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrobotic/astrobotic-2026-08-07T161817.png
security:
- kind: domain-security
  name: Astrobotic Domain Security
  slug: astrobotic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astrobotic
tags:
- Company
- Space
- Aerospace
- Robotics
- Lunar Logistics
- Spacecraft
- Satellite
- Defense and Space
website: https://www.astrobotic.com/
---
