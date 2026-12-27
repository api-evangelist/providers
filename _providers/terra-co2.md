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
- group: company
  title: ''
  type: BlogRSS
  url: https://terraco2.com/feed/
- group: auth
  href: https://artifacts.apis.io/terra-co2/security/terra-co2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terra-co2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://terraco2.com/
- group: company
  title: ''
  type: About
  url: https://terraco2.com/about/
- group: operate
  title: ''
  type: Support
  url: https://terraco2.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terraco2.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terraco2.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terra-co2-technology
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/terra-co2_stock/
- group: agent
  href: https://artifacts.apis.io/terra-co2/llms/terra-co2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terra-co2-llms.txt
- group: commercial
  href: https://artifacts.apis.io/terra-co2/terms/terra-co2-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terra-co2-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terra-co2/privacy/terra-co2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terra-co2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terra-co2/eligibility/terra-co2-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terra-co2-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/terra-co2/data-license/terra-co2-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terra-co2-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Terra CO2 Technology manufactures and sells a physical product - OPUS SCM and OPUS ZERO cement replacements shipped by the ton into concrete plants - so there is no software product to expose; terraco2.com is a WordPress marketing site with no developer portal, no api/developer/docs subdomain resolving in DNS, and no published OpenAPI, GraphQL, MCP or agent card.
  evidence:
  - status: 404
    url: https://terraco2.com/openapi.json
  - status: 404
    url: https://terraco2.com/.well-known/agent-card.json
  - status: 200
    url: https://terraco2.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-30'
description: Terra CO2 Technology is a Golden, Colorado climate-technology and building-materials manufacturer that produces low-carbon replacements for Portland cement. Its commercial product, OPUS SCM, is a supplementary cementitious material that replaces up to 50% of the Portland cement in a concrete mix as a drop-in substitute for legacy SCMs such as fly ash, cutting CO2 by roughly 70% and NOx by roughly 90% per ton replaced, and it is produced from abundant silicate feedstocks rather than coal-plant by-products. A second product, OPUS ZERO, targets a full zero-carbon cement replacement and is in concrete trials. The company runs a pilot and materials R&D facility in Golden and is building a 240,000-ton-per-year commercial plant in Cleburne, Texas, backed by more than $250M raised from climate and construction investors including Cemex Ventures. Terra CO2 sells physical material into the construction supply chain; it publishes no developer program, no public API, and no machine-readable
  API contract.
image: https://terraco2.com/wp-content/uploads/2026/05/logo-header.svg
layout: provider
modified: '2026-10-06'
name: Terra CO2
nav: Providers
network: true
overview: 'Terra CO2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Building Materials, Construction, Cement, and Concrete.


  Terra CO2''s developer surface includes support and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terra-co2/terra-co2-2026-10-11T130814.png
security:
- kind: domain-security
  name: Terra CO2 Domain Security
  slug: terra-co2-domain-security
  summary_line: TLSv1.3 · DMARC
slug: terra-co2
tags:
- Company
- Building Materials
- Construction
- Cement
- Concrete
- Climate Tech
- Carbon Reduction
- Sustainability
- Manufacturing
- Materials Science
website: https://terraco2.com/
---
