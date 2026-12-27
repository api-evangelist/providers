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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/genscript-probio/security/genscript-probio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genscript-probio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.probiocdmo.com/
- group: company
  title: ''
  type: About
  url: https://www.probiocdmo.com/about-us.html
- group: operate
  title: ''
  type: Support
  url: https://www.probiocdmo.com/online_request/general
- group: start
  title: ''
  type: SignUp
  url: https://www.probiocdmo.com/customer/signup
- group: start
  title: ''
  type: Login
  url: https://www.probiocdmo.com/customer/login
- group: company
  title: ''
  type: Blog
  url: https://www.probiocdmo.com/special/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.probiocdmo.com/standard_t_c.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.probiocdmo.com/privacy_policy.html
- group: agent
  href: https://artifacts.apis.io/genscript-probio/llms/genscript-probio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genscript-probio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/genscript-probio/plans/genscript-probio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genscript-probio-plans-pricing.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.probiocdmo.com/information-security.html
- group: auth
  href: https://artifacts.apis.io/genscript-probio/security/genscript-probio-trust-center.yml
  title: ''
  type: Compliance
  url: security/genscript-probio-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/genscript-probio/terms/genscript-probio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/genscript-probio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/genscript-probio/privacy/genscript-probio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/genscript-probio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/genscript-probio/eligibility/genscript-probio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/genscript-probio-eligibility.yml
coverage:
  checked: '2026-08-21'
  detail: GenScript ProBio is a biologics and cell & gene therapy contract manufacturer whose product is laboratory and cGMP manufacturing services, not software — its 213-URL sitemap contains no developer, API, or integration page, api./developer./docs. subdomains do not resolve, no GitHub organization exists, and the only account surface is a quote-request form and a customer login.
  evidence:
  - status: 404
    url: https://www.probiocdmo.com/openapi.json
  - status: 404
    url: https://www.probiocdmo.com/llms.txt
  - status: 403
    url: https://www.probiocdmo.com/.well-known/agent-card.json
  - status: 200
    url: https://www.probiocdmo.com/sitemap.xml
  - status: 404
    url: https://api.github.com/orgs/genscript-probio
  reason: not-a-software-company
  state: none
created: '2026-08-21'
description: 'GenScript ProBio (ProBio) is the biologics and cell & gene therapy contract development and manufacturing organization (CDMO) segment of GenScript Biotech Corporation (HKEX 1548), operating from sites in the United States, the Netherlands, South Korea, Hong Kong, Shanghai, Nanjing and Zhenjiang. It provides end-to-end drug-discovery-to-commercialization services covering antibody and ADC discovery, antibody engineering and humanization, developability assessment, cell line development, bioanalytical and bioassay services, process development, and cGMP clinical and commercial manufacturing of recombinant proteins, plasmid DNA, lentiviral and AAV viral vectors, mRNA and cell therapies, having supported more than 150 IND approvals since 2017. ProBio is a laboratory and manufacturing services business rather than a software vendor: it publishes no developer portal, no API reference and no machine-readable contract, and customer engagement runs through a quote request form and an
  authenticated customer account area.'
image: https://www.probiocdmo.com/gsfiles/j/img/logo.png
layout: provider
modified: '2026-08-21'
name: Genscript Probio
nav: Providers
network: true
overview: 'Genscript Probio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Pharmaceuticals, and Contract Manufacturing.


  Genscript Probio''s developer surface includes support, signup flow, engineering blog, and 13 more developer resources.'
plans:
- name: Genscript Probio Plans Pricing
  plan_count: 0
  slug: genscript-probio-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genscript-probio/genscript-probio-2026-09-02T145557.png
security:
- kind: domain-security
  name: Genscript Probio Domain Security
  slug: genscript-probio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Genscript Probio Trust Center
  slug: genscript-probio-trust-center
  summary_line: trust center published
slug: genscript-probio
tags:
- Company
- Biotechnology
- Life Sciences
- Pharmaceuticals
- Contract Manufacturing
- CDMO
- Cell and Gene Therapy
- Biologics
- Manufacturing
website: https://www.probiocdmo.com/
---
