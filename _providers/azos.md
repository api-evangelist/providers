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
  url: https://azos.com.br
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azos.com.br/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azos.com.br/termos-de-uso
- group: operate
  title: ''
  type: Support
  url: https://www.azos.com.br/perguntas-frequentes
- group: company
  title: ''
  type: Blog
  url: https://www.azos.com.br/vida-segura
- group: auth
  href: https://artifacts.apis.io/azos/security/azos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azos-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/azos/terms/azos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azos/privacy/azos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azos/eligibility/azos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azos/ai-preferences/azos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azos/data-license/azos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azos-data-license.yml
created: '2026-07-17'
description: Azos is a Brazilian insurtech (founded 2021) that sells fully digital life insurance directly to consumers and through a broker (corretor) channel. Its products include life insurance, serious-illness coverage, accidental-disability coverage, and funeral assistance, all contracted online in minutes with no medical exam, transparent pricing from around R$5/month, and coverage up to R$1 million. The company positions itself as "seguro de vida sem burocracia" (life insurance without bureaucracy) and is backed by Prosus Ventures. Azos runs a consumer app and a broker portal but publishes no public developer API surface at this time.
image: https://storage.googleapis.com/webflow-files/azos-thumb-link.jpg
layout: provider
modified: '2026-07-18'
name: Azos
nav: Providers
network: true
overview: 'Azos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Insurance, Insurtech, and Life Insurance.


  Azos'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 16.6
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/azos/azos-2026-07-25T202116.png
security:
- kind: domain-security
  name: Azos Domain Security
  slug: azos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: azos
tags:
- Company
- Fintech
- Insurance
- Insurtech
- Life Insurance
- Brazil
- Financial Services
- Digital Insurance
website: https://azos.com.br
---
