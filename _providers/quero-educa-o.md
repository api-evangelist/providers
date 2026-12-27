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
  url: https://sobre.quero.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/techatquero
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/queroeducacao
- group: operate
  title: ''
  type: Support
  url: https://querobolsa.com.br/central-de-ajuda
- group: commercial
  title: ''
  type: TermsOfService
  url: https://querobolsa.com.br/ajuda/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://querobolsa.com.br/ajuda/privacidade
- group: auth
  href: https://artifacts.apis.io/quero-educa-o/security/quero-educa-o-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quero-educa-o-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/quero-educa-o/terms/quero-educa-o-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quero-educa-o-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quero-educa-o/privacy/quero-educa-o-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quero-educa-o-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quero-educa-o/eligibility/quero-educa-o-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quero-educa-o-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/quero-educa-o/data-license/quero-educa-o-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quero-educa-o-data-license.yml
created: '2026-07-17'
description: Quero Educação is a Brazilian education-technology company that operates a marketplace connecting students with higher-education institutions across Brazil. Its flagship product Quero Bolsa lets students compare colleges, courses and schools with price transparency and enroll online at discounted tuition, while a suite of institution-facing products — Nota Quero (online entrance exams), Matrícula Digital (digital enrollment), Quero Pago (tuition payments) and Quero Analytics (data intelligence) — helps partner schools fill seats and manage admissions. The company is a 500 Global portfolio company. It maintains a private GitHub organization and a public engineering blog on Medium, but exposes no public developer API, developer portal, or published API documentation at this time; this profile captures its public identity, domain-security posture, and commercial/legal surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quero-educa-o.png
layout: provider
modified: '2026-07-20'
name: Quero Educação
nav: Providers
network: true
overview: 'Quero Educação is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Marketplace, and Brazil.


  Quero Educação''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quero-educa-o/quero-educa-o-2026-09-02T152640.png
security:
- kind: domain-security
  name: Quero Educação Domain Security
  slug: quero-educa-o-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quero-educa-o
tags:
- Company
- Education
- EdTech
- Marketplace
- Brazil
- Scholarships
- Higher Education
- Enrollment
website: https://sobre.quero.com
---
