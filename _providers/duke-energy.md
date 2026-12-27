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
  href: https://artifacts.apis.io/duke-energy/security/duke-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duke-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duke-energy-corporation
- group: company
  title: ''
  type: Website
  url: https://www.duke-energy.com
description: Duke Energy is one of the largest electric power holding companies in the United States, supplying electricity and natural gas to millions of customers across the Southeast and Midwest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duke-energy.png
layout: provider
modified: '2026-04-28'
name: Duke Energy
nav: Providers
network: true
overview: Duke Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500 and Utilities.
press:
- date: ''
  title: News Releases | Duke Energy | News Center
  url: https://news.duke-energy.com/releases/duke-energy-focused-on-customers-futurestrategy-ceo-tells-shareholders?page=3
- date: ''
  title: 'Duke Energy''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/duke-energy-ai-strategy-analysis-of-dominance-in-utilities-ai/
- date: ''
  title: Duke Energy leverages AI to protect customers and combat ...
  url: https://investors.duke-energy.com/news/news-details/2026/Duke-Energy-leverages-AI-to-protect-customers-and-combat-scams/default.aspx
- date: ''
  title: Duke Energy
  url: https://www.facebook.com/duke.energy/posts/ai-and-emerging-technologies-are-reshaping-energy-demand-and-duke-energy-is-read/1246937060796699/
- date: ''
  title: Duke Energy leverages AI to protect customers and combat ...
  url: https://www.prnewswire.com/news-releases/duke-energy-leverages-ai-to-protect-customers-and-combat-scams-302686573.html
random_paper: 0
score:
  band: minimal
  composite: 0.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 2.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 0.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 0.0
  previous_composite: 0.9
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
security:
- kind: domain-security
  name: Duke Energy Domain Security
  slug: duke-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: duke-energy
tags:
- Fortune 500
- Utilities
website: https://www.duke-energy.com
---
