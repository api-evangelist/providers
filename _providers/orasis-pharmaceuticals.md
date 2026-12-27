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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://orasis-pharma.com/
- group: company
  title: ''
  type: About
  url: https://orasis-pharma.com/about
- group: operate
  title: ''
  type: Support
  url: https://orasis-pharma.com/contact
- group: company
  title: ''
  type: Blog
  url: https://orasis-pharma.com/press-releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orasis-pharma.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orasis-pharma.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/orasis-pharmaceuticals/security/orasis-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orasis-pharmaceuticals-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/orasis-pharmaceuticals/llms/orasis-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orasis-pharmaceuticals-llms.txt
- group: commercial
  href: https://artifacts.apis.io/orasis-pharmaceuticals/terms/orasis-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orasis-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orasis-pharmaceuticals/privacy/orasis-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orasis-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orasis-pharmaceuticals/eligibility/orasis-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orasis-pharmaceuticals-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orasis-pharmaceuticals/data-license/orasis-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orasis-pharmaceuticals-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Orasis Pharmaceuticals is a commercial-stage ophthalmic drug maker whose product is a prescription eye drop (QLOSI); its three HubSpot-hosted sites carry no /developers, /api or /docs section at all, and every contract-discovery path probed on orasis-pharma.com, qlosi.com and qlosiecp.com returned the CMS 404 page.
  evidence:
  - status: 404
    url: https://orasis-pharma.com/openapi.json
  - status: 404
    url: https://orasis-pharma.com/api-docs
  - status: 404
    url: https://orasis-pharma.com/.well-known/api-catalog
  - status: 404
    url: https://qlosi.com/.well-known/agent-card.json
  - status: 200
    url: https://orasis-pharma.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Orasis Pharmaceuticals is an ophthalmic pharmaceutical company with offices in the United States and Israel, focused on treatments for presbyopia — the age-related loss of near vision that affects roughly two billion people worldwide. Its lead product, QLOSI (pilocarpine hydrochloride ophthalmic solution) 0.4%, is a preservative-free, single-use-vial prescription eye drop approved by the FDA in October 2023 and commercially available in the United States, with a follow-on candidate (BESKA) submitted for approval in Australia. The company is backed by life-sciences investors including Sequoia Capital, Johnson & Johnson Innovation and Arboretum Ventures. Orasis sells a regulated pharmaceutical product, not software: it operates a corporate marketing site plus product sites for patients (qlosi.com) and eye care professionals (qlosiecp.com), and publishes no developer program, public API, SDK, webhook surface or machine-readable API contract of any kind.'
image: https://orasis-pharma.com/hubfs/HQ%20Only/Orasis_Pharmaceuticals_Logo_RGB.svg
layout: provider
modified: '2026-08-26'
name: Orasis Pharmaceuticals
nav: Providers
network: true
overview: 'Orasis Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Life Sciences, Ophthalmology, and Healthcare.


  Orasis Pharmaceuticals'' developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orasis-pharmaceuticals/orasis-pharmaceuticals-2026-09-02T150854.png
security:
- kind: domain-security
  name: Orasis Pharmaceuticals Domain Security
  slug: orasis-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orasis-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Life Sciences
- Ophthalmology
- Healthcare
- Vision
- Presbyopia
- Biotechnology
- Israel
website: https://orasis-pharma.com/
---
