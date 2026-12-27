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
  href: https://artifacts.apis.io/viatris/security/viatris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viatris-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viatris
- group: company
  title: Viatris Global Healthcare
  type: Website
  url: https://www.viatris.com/en
- group: start
  title: Viatris Active Pharmaceutical Ingredients
  type: Portal
  url: https://www.viatris.com/en/products/api
- group: docs
  title: About Viatris
  type: Reference
  url: https://www.viatris.com/en/about-us
created: '2024-01-01'
description: Viatris Inc. is a global healthcare company formed in November 2020 through the combination of Mylan and Pfizer's Upjohn division. Viatris is one of the world's largest producers of Active Pharmaceutical Ingredients (APIs) and generic medicines, serving patients in more than 165 countries. The company has undergone significant strategic restructuring, divesting its India API business and women's healthcare business. Viatris focuses on branded generics, complex generics, biosimilars, and branded specialty medicines. No public developer API program or developer portal has been identified; the company operates in B2B pharmaceutical supply chain contexts without a public technology integration API offering.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viatris.png
layout: provider
modified: '2026-05-03'
name: Viatris
nav: Providers
network: true
overview: 'Viatris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Healthcare, Generics, and Life Sciences.


  Viatris'' developer surface includes developer portal and 4 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 7.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 5.6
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
screenshot: https://apis.io/screenshots/viatris/viatris-2026-06-20T201013.png
security:
- kind: domain-security
  name: Viatris Domain Security
  slug: viatris-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viatris
tags:
- Pharmaceuticals
- Healthcare
- Generics
- Life Sciences
website: https://www.viatris.com/en
---
