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
  href: https://artifacts.apis.io/nextera-energy/security/nextera-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextera-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextera-energy-inc
- group: company
  title: ''
  type: Website
  url: https://www.nexteraenergy.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.investor.nexteraenergy.com
- group: company
  title: ''
  type: Newsroom
  url: https://newsroom.nexteraenergy.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.nexteraenergy.com/sustainability.html
- group: other
  title: ''
  type: Subsidiary
  url: https://www.fpl.com
- group: other
  title: ''
  type: Subsidiary
  url: https://www.nexteraenergyresources.com
created: '2026-03-21'
description: NextEra Energy, Inc. is a Fortune 500 American energy company and one of the largest electric utility holding companies in the United States. It is the world's largest generator of renewable energy from the wind and sun, and a world leader in battery storage. NextEra Energy operates principally through its two subsidiaries, Florida Power & Light (FPL) and NextEra Energy Resources. This repository captures the public-facing digital surface, corporate touchpoints, and any developer or data resources for NextEra Energy. No public REST APIs, developer portal, or machine-readable data feeds have been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextera-energy.png
layout: provider
modified: '2026-04-28'
name: NextEra Energy
nav: Providers
network: true
overview: NextEra Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Electric Utility, Fortune 500, Renewable Energy, and Solar.
press:
- date: ''
  title: Google, NextEra Energy to revive nuclear plant to boost ...
  url: https://www.esgdive.com/news/google-nextera-energy-revive-nuclear-plant-boost-clean-energy-generation/804008/
- date: ''
  title: NextEra Energy is seeking to acquire Dominion ...
  url: https://www.facebook.com/APNews/posts/nextera-energy-is-seeking-to-acquire-dominion-energy-in-an-all-stock-deal-valued/1358108056177100/
- date: ''
  title: NextEra seeks Dominion to create massive power ...
  url: https://www.pbs.org/newshour/nation/nextera-seeks-dominion-to-create-massive-power-company-as-ai-drives-energy-demand
- date: ''
  title: NextEra Energy and Google Announce New Collaboration to ...
  url: https://www.investor.nexteraenergy.com/news-and-events/news-releases/2025/10-27-2025-203948689
- date: ''
  title: NextEra Energy and Google Cloud Announce Landmark ...
  url: https://newsroom.nexteraenergy.com/2025-12-08-NextEra-Energy-and-Google-Cloud-Announce-Landmark-Strategic-Energy-and-Technology-Partnership-to-Accelerate-AI-Growth-and-Transform-the-Energy-Industry?l=12
random_paper: 14
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nextera-energy/nextera-energy-2026-06-20T190258.png
security:
- kind: domain-security
  name: NextEra Energy Domain Security
  slug: nextera-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nextera-energy
tags:
- Energy
- Electric Utility
- Fortune 500
- Renewable Energy
- Solar
- Sustainability
- Utilities
- Wind
- Clean Energy
website: https://www.nexteraenergy.com
---
