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
  href: https://artifacts.apis.io/quidelortho/security/quidelortho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quidelortho-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Quidel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quidelortho
- group: company
  title: ''
  type: Website
  url: https://www.quidelortho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.quidelortho.com/
- group: start
  title: ''
  type: Portal
  url: https://www.myquidel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quidelortho.com/global/en/our-company/news-and-events
created: '2026-05-04'
description: QuidelOrtho is a diagnostics company that transforms diagnostic data into action across the entire healthcare spectrum, from home testing to hospital laboratories. The company offers over 550 assays in more than 140 countries and territories. QuidelOrtho maintains technical documentation libraries, customer portals (MyQuidel and Ortho Plus), and a comprehensive Instructions for Use library for healthcare professionals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quidelortho.png
layout: provider
modified: '2026-05-04'
name: QuidelOrtho
nav: Providers
network: true
overview: 'QuidelOrtho is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Healthcare, Medical Devices, In Vitro Diagnostics, and Laboratory.


  QuidelOrtho''s developer surface includes documentation, developer portal, engineering blog, and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 9.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 7.5
  provenance: null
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
screenshot: https://apis.io/screenshots/quidelortho/quidelortho-2026-06-20T192436.png
security:
- kind: domain-security
  name: QuidelOrtho Domain Security
  slug: quidelortho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quidelortho
tags:
- Diagnostics
- Healthcare
- Medical Devices
- In Vitro Diagnostics
- Laboratory
website: https://www.quidelortho.com/
---
