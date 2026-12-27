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
  href: https://artifacts.apis.io/fortem-technologies/security/fortem-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortem-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortemtech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fortemtech.com/products/skydome-manager/
- group: operate
  title: ''
  type: Support
  url: https://fortemtechnologies-experiences.force.com/customersuccess/s/login/
- group: company
  title: ''
  type: Blog
  url: https://fortemtech.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fortemtech.com/policies/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fortemtech.com/policies/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/fortem-technologies/llms/fortem-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortem-technologies-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fortem-technologies/terms/fortem-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fortem-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fortem-technologies/privacy/fortem-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fortem-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fortem-technologies/eligibility/fortem-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fortem-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fortem-technologies/ai-preferences/fortem-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fortem-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fortem-technologies/data-license/fortem-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fortem-technologies-data-license.yml
created: '2026-07-17'
description: Fortem Technologies is an airspace security and defense company based in Lindon, Utah that builds counter-unmanned aircraft systems (C-UAS) for military, government, critical infrastructure, and commercial customers. Its SkyDome System combines TrueView AESA radars, long-range TrueView cameras, RF sensors, and the autonomous DroneHunter interceptor into a single detect-track-defeat capability, orchestrated by SkyDome Manager command-and-control software. SkyDome Manager exposes REST, realtime, and track-only integration APIs so third-party C2 platforms (such as the U.S. Army FAAD C2 and Lockheed Martin systems) can exchange over a hundred fields and commands for airspace awareness and drone mitigation. Fortem is backed by Lockheed Martin, DCVC, Toshiba, Boeing, and other strategic investors, and its systems have been selected for high-profile deployments including protection of venues at the 2026 FIFA World Cup.
image: https://www.fortemtech.com/assets/img/logo/logo.svg
layout: provider
modified: '2026-07-19'
name: Fortem Technologies
nav: Providers
network: true
overview: 'Fortem Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Counter-Drone, C-UAS, Airspace Security, and Defense.


  Fortem Technologies'' developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance: null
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
screenshot: https://apis.io/screenshots/fortem-technologies/fortem-technologies-2026-07-25T215005.png
security:
- kind: domain-security
  name: Fortem Technologies Domain Security
  slug: fortem-technologies-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fortem-technologies
tags:
- Company
- Counter-Drone
- C-UAS
- Airspace Security
- Defense
- Radar
- Command and Control
- Drone Detection
- Aerospace
website: https://fortemtech.com/
---
