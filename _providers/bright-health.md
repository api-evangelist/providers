---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://brighthealthplan.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.neuehealth.com/bhc/brighthealthcare — a different registrable domain (brighthealthplan.com -> neuehealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://www.neuehealth.com/blog
- group: auth
  href: https://artifacts.apis.io/bright-health/security/bright-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brighthealthplan.com/
coverage:
  checked: '2026-08-10'
  detail: Bright HealthCare shut down all health-plan operations effective 2024-12-31 and brighthealthplan.com now 301s to a NeueHealth runout notice; the old www.brighthealthplan.com host 301s to www.brighthealthcare.com, which returns HTTP 530 with no origin behind it, and the successor NeueHealth site publishes no developer, API or interoperability page at all.
  evidence:
  - status: 530
    url: https://www.brighthealthplan.com/
  - status: 200
    url: https://brighthealthplan.com/
  - status: 404
    url: https://www.neuehealth.com/developers
  - status: 404
    url: https://www.neuehealth.com/interoperability
  - status: 404
    url: https://www.neuehealth.com/.well-known/api-catalog
  - status: 404
    url: https://api.github.com/orgs/brighthealth
  reason: defunct
  state: none
created: '2026-07-17'
description: Bright Health Group was a Minneapolis-based healthtech and health-insurance company founded in 2016 by former UnitedHealthcare CEO Bob Sheehy, offering individual, family, and Medicare Advantage plans on the ACA exchanges through its Bright HealthCare brand. Backed by Redpoint Ventures and other venture investors, the company went public in 2021, then exited the insurance business, rebranded to NeueHealth in January 2024 to focus on value-based care delivery (NeueCare) and provider enablement (NeueSolutions), and shut down all remaining Bright HealthCare health-plan operations effective December 31, 2024. NeueHealth was subsequently taken private by New Enterprise Associates. Bright Health never published a public developer program, API, or documentation surface; runout operations are handled under the NeueHealth corporate brand.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bright-health.png
layout: provider
modified: '2026-10-06'
name: Bright Health
nav: Providers
network: true
overview: 'Bright Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Health Insurance, Insurance, and Medicare Advantage.


  Bright Health''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.24
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright-health/bright-health-2026-07-25T203825.png
security:
- kind: domain-security
  name: Bright Health Domain Security
  slug: bright-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bright-health
tags:
- Company
- Health Tech
- Health Insurance
- Insurance
- Medicare Advantage
- ACA
- Value-Based Care
- Defunct Brand
website: https://brighthealthplan.com/
---
