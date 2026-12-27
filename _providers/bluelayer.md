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
  href: https://artifacts.apis.io/bluelayer/security/bluelayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluelayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluelayer.io
- group: company
  title: ''
  type: Blog
  url: https://bluelayer.io/blogs/
- group: start
  title: ''
  type: Login
  url: https://app.bluelayer.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluelayer.io/pdfs/privacy-policy_250725.pdf
- group: other
  href: https://artifacts.apis.io/bluelayer/privacy/bluelayer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluelayer-privacy-policy.yml
created: '2026-07-17'
description: BlueLayer is an operating-system platform for carbon-project developers, providing infrastructure to collect project data, run automated digital measurement, reporting and verification (dMRV), manage the carbon-credit lifecycle from estimation through retirement, and generate revenue by distributing and selling credits while reducing compliance burden. The product spans project operations, a revenue engine, credit management, a stakeholder DataHub, customizable dashboards, and integrations with registries, CRMs, accounting software, and ERPs. Backed by Point Nine, BlueLayer was added to the API Evangelist network as a portfolio-lead stub; as of this enrichment pass no public developer API, documentation, SDKs, or OpenAPI surface was found — the platform is accessed via its hosted web application.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluelayer.png
layout: provider
modified: '2026-07-18'
name: BlueLayer
nav: Providers
network: true
overview: 'BlueLayer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Credits, Climate, Sustainability, and Carbon Markets.


  BlueLayer''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.6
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
screenshot: https://apis.io/screenshots/bluelayer/bluelayer-2026-07-25T203453.png
security:
- kind: domain-security
  name: BlueLayer Domain Security
  slug: bluelayer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluelayer
tags:
- Company
- Carbon Credits
- Climate
- Sustainability
- Carbon Markets
- dMRV
- Verification
- ESG
website: https://bluelayer.io
---
