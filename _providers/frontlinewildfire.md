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
  href: https://artifacts.apis.io/frontlinewildfire/security/frontlinewildfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontlinewildfire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontlinewildfire.com
- group: company
  title: ''
  type: Blog
  url: https://www.frontlinewildfire.com/wildfire-news-and-resources/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frontlinewildfire.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frontlinewildfire.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: mailto:support@frontlinewildfire.com
- group: company
  title: ''
  type: About
  url: https://www.frontlinewildfire.com/about-frontline-wildfire-defense/
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/frontline-wildfire-defense/id1508096232
- group: commercial
  href: https://artifacts.apis.io/frontlinewildfire/terms/frontlinewildfire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frontlinewildfire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frontlinewildfire/privacy/frontlinewildfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frontlinewildfire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/frontlinewildfire/eligibility/frontlinewildfire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frontlinewildfire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/frontlinewildfire/ai-preferences/frontlinewildfire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/frontlinewildfire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/frontlinewildfire/data-license/frontlinewildfire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frontlinewildfire-data-license.yml
created: '2026-07-17'
description: Frontline Wildfire Defense is a wildfire protection company that designs, manufactures, and installs exterior sprinkler defense systems for homes, businesses, wineries, summer camps, and new-home communities. The system combines roof- and ground-mounted sprinklers, a pump, and water/foam concentrate with a mobile app (iOS and Android) that lets property owners remotely activate the system, monitor nearby wildfires on a live fire map, and receive evacuation alerts. The company also publishes wildfire risk maps, home-hardening and defensible-space guidance, and works through a network of partner installers. Backed by Norwest Venture Partners. This is a consumer/hardware company profile; no public developer API surface was found during enrichment.
image: https://www.frontlinewildfire.com/wp-content/uploads/2022/05/Frontline-Wildfire-Defense-Favicon-300x300.jpg
layout: provider
modified: '2026-07-19'
name: Frontlinewildfire
nav: Providers
network: true
overview: 'Frontlinewildfire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wildfire Defense, Home Protection, Fire Safety, and Consumer Hardware.


  Frontlinewildfire''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontlinewildfire/frontlinewildfire-2026-07-25T215251.png
security:
- kind: domain-security
  name: Frontlinewildfire Domain Security
  slug: frontlinewildfire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frontlinewildfire
tags:
- Company
- Wildfire Defense
- Home Protection
- Fire Safety
- Consumer Hardware
- IoT
- Mobile App
- Sprinkler Systems
- Insurance
website: https://frontlinewildfire.com
---
