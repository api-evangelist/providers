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
  href: https://artifacts.apis.io/regbase/security/regbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regbase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regbase.com
- group: start
  title: ''
  type: Login
  url: https://app.regbase.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regbase.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://regbase.cal.com/natalie/30min
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/regbase
- group: company
  title: ''
  type: Twitter
  url: https://x.com/theregbase
- group: other
  href: https://artifacts.apis.io/regbase/privacy/regbase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/regbase-privacy-policy.yml
created: '2026-07-17'
description: Regbase is an AI-native regulatory intelligence platform that helps legal teams, compliance professionals, researchers, and government vendors monitor new and proposed laws worldwide. The platform uses AI agents to identify regulatory changes across 195 countries and 50 US states, surfacing draft bills, consultations, compliance requirements, and opportunities like grants from hard-to-find government sources, non-English publications, and informal channels that traditional tools miss. Regbase then analyzes those changes automatically and alerts users to updates relevant to their practice areas, spanning employment and labor, AI governance, healthcare, privacy, climate and sustainability, government contracting, and other regulated industries. Founded in 2026 and part of Y Combinator's Spring 2026 batch, Regbase is based in San Francisco. This profile was surfaced as a Y Combinator portfolio company and enriched by the API Evangelist network; at the time of enrichment Regbase
  publishes a login-only web application and no public API, developer documentation, or SDK.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/regbase.png
layout: provider
modified: '2026-07-21'
name: Regbase
nav: Providers
network: true
overview: 'Regbase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regulatory Intelligence, Compliance, RegTech, and Legal Tech.


  Regbase''s developer surface includes support and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 13.3
      score: 5.5
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.27
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regbase/regbase-2026-09-02T153241.png
security:
- kind: domain-security
  name: Regbase Domain Security
  slug: regbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regbase
tags:
- Company
- Regulatory Intelligence
- Compliance
- RegTech
- Legal Tech
- GovTech
- Regulatory Monitoring
- Artificial Intelligence
website: https://regbase.com
---
