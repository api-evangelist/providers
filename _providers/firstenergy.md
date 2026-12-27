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
  href: https://artifacts.apis.io/firstenergy/security/firstenergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstenergy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/firstenergy-corp
- group: company
  title: ''
  type: Website
  url: https://www.firstenergycorp.com
- group: other
  title: ''
  type: Third-Party Data Access
  url: https://www.firstenergycorp.com/third_party_data_access.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.firstenergycorp.com/help/privacy_policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.firstenergycorp.com/help/terms_conditions.html
created: '2026-03-21'
description: FirstEnergy is one of the largest investor-owned electric systems in the United States, with utilities serving customers in Ohio, Pennsylvania, New Jersey, West Virginia, Maryland, and New York. FirstEnergy does not publish a public developer portal or open API catalog. Customer energy data is shared with authorized Curtailment Service Providers and Conservation Service Providers under its Third-Party Data Access program in Pennsylvania, and bulk utility data is exchanged with state regulators and grid operators through Electronic Data Interchange (EDI) and other industry-standard interfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/firstenergy.png
layout: provider
modified: '2026-04-28'
name: FirstEnergy
nav: Providers
network: true
overview: FirstEnergy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Fortune 500, Investor-Owned Utility, and Utilities.
press:
- date: ''
  title: Cameras with Artificial Intelligence Aim to Enhance Electric ...
  url: https://www.firstenergycorp.com/newsroom/featured_stories/cameras-with-ai-aim-to-enhance-electric-service-reliability.html
- date: ''
  title: FirstEnergy Board Chair, President and CEO Brian X. ...
  url: https://www.prnewswire.com/news-releases/firstenergy-board-chair-president-and-ceo-brian-x-tierney-participates-in-pennsylvania-energy-and-innovation-summit-302506041.html
- date: ''
  title: FirstEnergy Board Chair, President and CEO Brian X. ...
  url: https://investors.firstenergycorp.com/investor-materials/news-releases/news-details/2025/FirstEnergy-Board-Chair-President-and-CEO-Brian-X--Tierney-Participates-in-Pennsylvania-Energy-and-Innovation-Summit/default.aspx
- date: ''
  title: The AEP Ohio-FirstEnergy joint venture would cost $1.1 billion. ...
  url: https://www.facebook.com/wosupublicmedia/posts/the-aep-ohio-firstenergy-joint-venture-would-cost-11-billion-filings-indicate-mu/1544948394305097/
- date: ''
  title: FirstEnergy Looks To Capture Long-Term Growth Amid AI ...
  url: https://www.investors.com/research/the-income-investor/firstenergy-stock-fe-ai-dividend-yield-earnings-growth-markets-investing/
random_paper: 2
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.37
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.4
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
screenshot: https://apis.io/screenshots/firstenergy/firstenergy-2026-06-20T181242.png
security:
- kind: domain-security
  name: FirstEnergy Domain Security
  slug: firstenergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: firstenergy
tags:
- Energy
- Fortune 500
- Investor-Owned Utility
- Utilities
website: https://www.firstenergycorp.com
---
