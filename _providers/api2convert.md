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
- description: Online File Conversion API
  name: Api2Convert
  slug: api2convert
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/api2convert/security/api2convert-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/api2convert-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/api2convert/security/api2convert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api2convert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.api2convert.com/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://blog.online-convert.com/tag/api/feed/
- group: other
  href: https://artifacts.apis.io/api2convert/compliance/api2convert-compliance.yml
  title: ''
  type: Attestations
  url: compliance/api2convert-compliance.yml
created: '2026-05-28'
description: Online File Conversion API
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api2convert.png
layout: provider
modified: '2026-05-28'
name: Api2Convert
nav: Providers
network: true
overview: 'Api2Convert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, File Conversion, and Documents.


  Api2Convert''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/api2convert/api2convert-2026-06-20T172224.png
security:
- kind: domain-security
  name: Api2Convert Domain Security
  slug: api2convert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Api2Convert Trust Center
  slug: api2convert-trust-center
  summary_line: ISO 27001, PCI DSS, GDPR
slug: api2convert
tags:
- Public APIs
- File Conversion
- Documents
website: https://www.api2convert.com/
---
