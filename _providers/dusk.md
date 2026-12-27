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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://dusk.app/blog/
- group: auth
  href: https://artifacts.apis.io/dusk/security/dusk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dusk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dusk.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dusk.app
- group: agent
  href: https://artifacts.apis.io/dusk/well-known/dusk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dusk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dusk/well-known/dusk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dusk-security.txt
- group: auth
  href: https://artifacts.apis.io/dusk/security/dusk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dusk-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.notion.so/Responsible-Disclosure-Policy-5f18bb6b86804eaf989c006131778b9c
created: '2026-07-17'
description: Dusk (dusk.app), tagline "Make the night," is a consumer mobile app backed by 500 Global. It publishes product documentation on a Notion-hosted docs site (docs.dusk.app) and maintains an RFC 9116 security.txt pointing to a public Responsible Disclosure Policy. Dusk was surfaced as a 500 Global portfolio company and added to the API Evangelist network; it exposes no public developer API, OpenAPI, or SDK surface at this time, so this profile captures its verifiable web, documentation, and security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dusk.png
layout: provider
modified: '2026-10-06'
name: Dusk
nav: Providers
network: true
overview: 'Dusk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mobile App, Social, and Nightlife.


  Dusk''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dusk/dusk-2026-07-25T212517.png
security:
- kind: domain-security
  name: Dusk Domain Security
  slug: dusk-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dusk Vulnerability Disclosure
  slug: dusk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dusk
tags:
- Company
- Consumer
- Mobile App
- Social
- Nightlife
website: https://dusk.app
---
