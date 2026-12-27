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
  type: Website
  url: https://brightpeaktx.com/
- group: company
  title: ''
  type: About
  url: https://brightpeaktx.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://brightpeaktx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightpeaktx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brightpeaktx.com/terms-of-service/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bright-peak-therapeutics
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/bright-peak-therapeutics-stock
- group: auth
  href: https://artifacts.apis.io/bright-peak-therapeutics/security/bright-peak-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-peak-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bright-peak-therapeutics/llms/bright-peak-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-peak-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bright-peak-therapeutics/terms/bright-peak-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bright-peak-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bright-peak-therapeutics/privacy/bright-peak-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bright-peak-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bright-peak-therapeutics/eligibility/bright-peak-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bright-peak-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bright-peak-therapeutics/data-license/bright-peak-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bright-peak-therapeutics-data-license.yml
coverage:
  checked: '2026-08-08'
  detail: Bright Peak Therapeutics is a clinical-stage biopharma whose product is a PD1-IL18 immunoconjugate, not software; brightpeaktx.com is a five-page WordPress marketing site (home, about, contact, privacy, terms) with no developer, docs, or API path at all.
  evidence:
  - status: 404
    url: https://brightpeaktx.com/openapi.json
  - status: 404
    url: https://brightpeaktx.com/llms.txt
  - status: 404
    url: https://brightpeaktx.com/.well-known/agent-card.json
  - status: 404
    url: https://brightpeaktx.com/developers
  - status: 200
    url: https://brightpeaktx.com/page-sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-08'
description: 'Bright Peak Therapeutics AG is a clinical-stage biotechnology company founded in 2018 and co-located in Allschwil, Switzerland (Switzerland Innovation Park Basel Area) and San Diego / Del Mar, California. The company engineers next-generation multi-functional immunotherapies for cancer and autoimmune disease, using a protein-engineering and site-specific chemical-conjugation platform to build multi-functional PD-1 inhibitors and cytokine immunoconjugates that combine novel and clinically validated mechanisms in a single molecule. Its lead program, BPT567, is a first-in-class PD1-IL18 immunoconjugate that entered a Phase 1/2a clinical trial. The company has raised a USD 90 million Series C led by Johnson & Johnson Innovation (JJDC) alongside Versant Ventures, RA Capital Management, Fidelity, Qatar Investment Authority, Invus, Venrock, KB Investment, Alexandria Venture Investments and Northleaf Capital Partners. Bright Peak is a therapeutics developer, not a software company:
  it publishes a corporate marketing site and no public developer program, API, SDK or machine-readable specification.'
image: https://brightpeaktx.com/wp-content/uploads/2021/03/brightpeak-logo.png
layout: provider
modified: '2026-08-08'
name: Bright Peak Therapeutics
nav: Providers
network: true
overview: Bright Peak Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Immunotherapy, and Oncology.
random_paper: 4
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bright-peak-therapeutics/bright-peak-therapeutics-2026-09-02T144943.png
security:
- kind: domain-security
  name: Bright Peak Therapeutics Domain Security
  slug: bright-peak-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bright-peak-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Immunotherapy
- Oncology
- Life Sciences
- Pharmaceuticals
- Switzerland
website: https://brightpeaktx.com/
---
