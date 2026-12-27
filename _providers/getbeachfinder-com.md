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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only discovery for 184,900 swimming spots, conditions, guides, water and outdoor activity providers, and campervan, motorhome and RV professionals.
  name: BeachFinder Agent Search API
  slug: beachfinder-agent-search-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/getbeachfinder-com/security/getbeachfinder-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/getbeachfinder-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/getbeachfinder-com/conformance/getbeachfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getbeachfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getbeachfinder-com/llms/getbeachfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbeachfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getbeachfinder-com/a2a/getbeachfinder-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getbeachfinder-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/getbeachfinder-com/well-known/getbeachfinder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbeachfinder-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getbeachfinder-com/well-known/getbeachfinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbeachfinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbeachfinder-com/hosts/getbeachfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbeachfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbeachfinder-com/vendors/getbeachfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbeachfinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbeachfinder.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbeachfinder.com/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://getbeachfinder.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://getbeachfinder.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://getbeachfinder.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getbeachfinder-com/security/getbeachfinder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbeachfinder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbeachfinder-com/security/getbeachfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbeachfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbeachfinder.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getbeachfinder.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: BeachFinder provides a mobile app and website offering live sea temperature, wind speed, UV index, water quality, waves, currents, surf cues and beach conditions for over 184,900 beaches, lakes and swimming spots worldwide. Users can view real‑time environmental data, photos, amenities, and share favorite spots. The service is free and targets travelers, surfers, swimmers and outdoor enthusiasts seeking up‑to‑date coastal information.
image: https://getbeachfinder.com/og-image.png
layout: provider
modified: '2026-11-09'
name: BeachFinder
nav: Providers
network: true
overview: 'BeachFinder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Beach, Weather, Travel, Outdoor, and Mobile.


  BeachFinder''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 85.7
    operational_transparency: 9.5
  previous_composite: 20.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbeachfinder-com/getbeachfinder-com-2026-12-08T212000.png
security:
- kind: domain-security
  name: BeachFinder Domain Security
  slug: getbeachfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BeachFinder Vulnerability Disclosure
  slug: getbeachfinder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: getbeachfinder-com
tags:
- Beach
- Weather
- Travel
- Outdoor
- Mobile
website: https://getbeachfinder.com/
---
