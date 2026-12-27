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
- group: other
  href: https://artifacts.apis.io/bodylabs/hosts/bodylabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bodylabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/bodylabs/vendors/bodylabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bodylabs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bodylabs/security/bodylabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bodylabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/bodylabs
coverage:
  checked: '2026-10-02'
  detail: The site is a Shopify storefront with no developer program or API documentation.
  evidence:
  - status: 200
    url: https://bodylabs.tech/
  reason: no-developer-program
  state: none
created: '2026-10-02'
description: Bodylabs is a health technology company focused on integrating biometric data and personalized wellness insights through a suite of APIs. The platform aggregates data from wearable devices, medical records, and user-reported metrics to provide developers with endpoints for activity tracking, nutrition analysis, sleep monitoring, and predictive health analytics. By offering secure, GDPR-compliant data handling and robust authentication mechanisms, Bodylabs enables healthcare providers, fitness apps, and research institutions to build innovative solutions that empower individuals to understand and improve their health outcomes. The company emphasizes data privacy, interoperability, and scalable cloud infrastructure to support enterprise-level integrations and consumer-facing applications.
layout: provider
modified: '2026-10-02'
name: Bodylabs
nav: Providers
network: true
overview: Bodylabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Biometric Data, Wellness, and Analytics.
random_paper: 8
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bodylabs/bodylabs-2026-11-03T122128.png
security:
- kind: domain-security
  name: Bodylabs Domain Security
  slug: bodylabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bodylabs
tags:
- Health Tech
- Biometric Data
- Wellness
- Analytics
website: https://equityzen.com/company/bodylabs
---
