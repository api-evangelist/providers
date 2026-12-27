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
  href: https://artifacts.apis.io/sento/security/sento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sento.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sento.io/datenschutz.html
- group: operate
  title: ''
  type: Support
  url: https://sento.io/kontakt.html
- group: other
  href: https://artifacts.apis.io/sento/privacy/sento-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sento-privacy-policy.yml
created: '2026-07-17'
description: sento is a Munich-based B2B software company (sento GmbH) building a cloud-based EDI (Electronic Data Interchange) platform that automates complex business-partner processes, letting companies replace slow, manual partner-integration workflows with automated document and data exchange. Founded by Nimar Blume and Felix Krauth and backed by Insight Partners, sento raised a EUR 9 million seed round to expand its partner-onboarding and document-automation product. As of this profile sento does not publish a public developer API, developer portal, or API documentation - only its corporate marketing site and legal pages are publicly available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sento.png
layout: provider
modified: '2026-07-21'
name: sento
nav: Providers
network: true
overview: 'sento is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EDI, B2B, Automation, and Integration.


  sento''s developer surface includes support and 4 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.94
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sento/sento-2026-09-02T154925.png
security:
- kind: domain-security
  name: sento Domain Security
  slug: sento-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sento
tags:
- Company
- EDI
- B2B
- Automation
- Integration
- Data Exchange
- Supply Chain
- Germany
website: https://sento.io/
---
