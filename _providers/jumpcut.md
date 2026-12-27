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
  href: https://artifacts.apis.io/jumpcut/security/jumpcut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jumpcut-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jumpcut.com
created: '2026-07-17'
description: 'Jumpcut (Jumpcut, Inc.) is a Y Combinator-backed, remote-first digital-media company founded in 2014 in Los Angeles that produces online courses about entrepreneurship and content creation — teaching viral YouTube growth, audience building, and launching digital products with marketing automation. It reached the API Evangelist network as a portfolio company of 500 Global and Canaan Partners. Jumpcut is a consumer education/creator business, not an API producer: it publishes no developer platform, API reference, or machine-readable API specification, so there is no API surface to onboard here. As of this profile its primary domain jumpcut.com does not resolve (registered via Namecheap through 2032 but serving no DNS/website), and customers reported losing account access in late 2025, indicating the product has wound down. Retained as an identity-only network stub.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jumpcut.png
layout: provider
modified: '2026-07-19'
name: Jumpcut
nav: Providers
network: true
overview: Jumpcut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Online Courses, Entrepreneurship, and EdTech.
random_paper: 16
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 18.4
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.23
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jumpcut/jumpcut-2026-12-08T222111.png
security:
- kind: domain-security
  name: Jumpcut Domain Security
  slug: jumpcut-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jumpcut
tags:
- Company
- Education
- Online Courses
- Entrepreneurship
- EdTech
- Creator Economy
- Video
- Y Combinator
website: https://jumpcut.com
---
