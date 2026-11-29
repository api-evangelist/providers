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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/amartha/security/amartha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amartha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amartha.com/en
- group: company
  title: ''
  type: About
  url: https://amartha.com/en/about-us/
- group: company
  title: ''
  type: Blog
  url: https://amartha.com/en/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://faq.amartha.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amartha.com/en/syarat-dan-ketentuan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amartha.com/en/kebijakan-privasi
- group: company
  title: ''
  type: Careers
  url: https://amartha.com/en/karir
- group: agent
  href: https://artifacts.apis.io/amartha/llms/amartha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amartha-llms.txt
- group: commercial
  href: https://artifacts.apis.io/amartha/terms/amartha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amartha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amartha/privacy/amartha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amartha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amartha/eligibility/amartha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amartha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amartha/ai-preferences/amartha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amartha-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amartha/data-license/amartha-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amartha-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: Amartha markets Embedded Lending and Institutional Investments to partner banks, insurers and technology companies, but neither product page publishes an integration reference — both route to an amartha.typeform.com contact form, and api./developer./docs.amartha.com do not resolve at all.
  evidence:
  - status: 200
    url: https://amartha.com/en/bisnis/embedded-lending
  - status: 200
    url: https://amartha.typeform.com/loan-channeling
  - status: 404
    url: https://amartha.com/openapi.json
  - status: 404
    url: https://amartha.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-08-06'
description: Amartha (PT Amartha Mikro Fintek, operating as Amartha Financial Group) is an Indonesian technology company founded in 2010 that builds digital financial infrastructure for the grassroots economy, connecting micro-entrepreneurs — predominantly women running micro and small businesses in rural villages — with affordable working capital from retail and institutional funders. Its consumer and agent brands include Amartha Prosper (investment), Celengan (savings), Modal (group loans), AmarthaLink (agent network) and the AmarthaFin mobile app for payments and bill purchase, alongside two business lines — Institutional Investments and Embedded Lending — that let banks, non-bank financial institutions, insurers and technology partners channel loans to Amartha borrowers. The company is headquartered at Amartha Village in South Jakarta, and runs its social impact programs through Amartha.org.
image: https://amartha.com/logo.svg
layout: provider
modified: '2026-08-06'
name: Amartha
nav: Providers
network: true
overview: 'Amartha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Microfinance.


  Amartha''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    base: 12.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amartha/amartha-2026-08-07T161308.png
security:
- kind: domain-security
  name: Amartha Domain Security
  slug: amartha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amartha
tags:
- Company
- Financial Services
- Fintech
- Lending
- Microfinance
- Peer-to-Peer Lending
- Financial Inclusion
- Payments
- Indonesia
website: https://amartha.com/en
---
