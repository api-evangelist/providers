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
  href: https://artifacts.apis.io/spider-capital/security/spider-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spider-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spidercapital.com
- group: company
  title: News
  type: Blog
  url: https://www.spidercapital.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spidercapital.com/legal
- group: operate
  title: Contact
  type: Support
  url: mailto:contact@spidercapital.com
- group: commercial
  href: https://artifacts.apis.io/spider-capital/terms/spider-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spider-capital-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/spider-capital/data-license/spider-capital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spider-capital-data-license.yml
created: '2026-07-17'
description: Spider Capital is a seed-stage venture capital firm investing in applied-AI enterprise cloud software that modernizes complex industrial sectors. The firm backs founders across construction, financial services, energy, government, healthcare, insurance, mining, manufacturing, supply chain, and transportation, citing 100+ enterprise cloud investments, a 70%+ seed-to-Series-A graduation rate, and portfolio companies including Mechanical Orchard, Imubit, CoLab, Percepto, Codoxo, Klir, Elara Spatial, and Logiwa. Surfaced as a portfolio company of foundry-group; it publishes no public API or developer surface (venture-capital firm), so this profile carries firm identity rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spider-capital.png
layout: provider
modified: '2026-07-21'
name: Spider Capital
nav: Providers
network: true
overview: 'Spider Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Seed Stage, Applied AI, and Enterprise Software.


  Spider Capital''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spider-capital/spider-capital-2026-09-02T160425.png
security:
- kind: domain-security
  name: Spider Capital Domain Security
  slug: spider-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spider-capital
tags:
- Company
- Venture Capital
- Seed Stage
- Applied AI
- Enterprise Software
- Industrial
- Investment
website: https://www.spidercapital.com
---
