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
  type: Blog
  url: https://lafraise.pro/blog/
- group: company
  title: ''
  type: Website
  url: https://lafraise.pro
- group: docs
  title: ''
  type: Documentation
  url: https://lafraise.pro/documentation-client
- group: commercial
  title: ''
  type: Pricing
  url: https://lafraise.pro/tarifs
- group: start
  title: ''
  type: Login
  url: https://app.lafraise.pro/fr/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lafraise.pro/conditions-generales-abonnement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lafraise.pro/mentions-legales
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lafraise-pro
- group: agent
  href: https://artifacts.apis.io/la-fraise-pro/llms/la-fraise-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-fraise-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/la-fraise-pro/well-known/la-fraise-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/la-fraise-pro-well-known.yml
- group: build
  href: https://artifacts.apis.io/la-fraise-pro/packages/la-fraise-pro-packages.yml
  title: ''
  type: Packages
  url: packages/la-fraise-pro-packages.yml
- group: design
  href: https://artifacts.apis.io/la-fraise-pro/conformance/la-fraise-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/la-fraise-pro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/la-fraise-pro/conformance/la-fraise-pro-conformance.yml
  title: ''
  type: Compliance
  url: conformance/la-fraise-pro-conformance.yml
- group: auth
  href: https://artifacts.apis.io/la-fraise-pro/security/la-fraise-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-fraise-pro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/la-fraise-pro/terms/la-fraise-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/la-fraise-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/la-fraise-pro/privacy/la-fraise-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/la-fraise-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/la-fraise-pro/eligibility/la-fraise-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/la-fraise-pro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/la-fraise-pro/data-license/la-fraise-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/la-fraise-pro-data-license.yml
created: '2026-07-17'
description: 'La Fraise (LA FRAISE PRO SAS) is a French SaaS platform that digitizes the administrative patient journey for dental practices and dental centers: interactive treatment quotes (devis), patient-education video, informed consent, mutual-insurer coverage requests, and compliant electronic signature, all handled remotely. The product integrates natively with the French dental practice-management market — LOGOSw, Julie, Veasy, CS Trophy, Visiodent, Ardion, WeClever, Desmos, Galaxie and Effigie — with real-time bidirectional sync for LOGOSw, Veasy and Desmos. More than 3,500 dentists are equipped. Patient data is hosted on HDS-certified AWS infrastructure in the European Union, in line with article L.1111-8 of the French Code de la sante publique, and electronic signature follows Agence du Numerique en Sante (ANS) norms. La Fraise publishes no public developer API; practice-management integrations are provisioned by its own technical team.'
image: https://lafraise.pro/favicon.png
layout: provider
modified: '2026-10-06'
name: La Fraise Pro
nav: Providers
network: true
overview: 'La Fraise Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Health Tech, and E-Signature.


  La Fraise Pro''s developer surface includes engineering blog, documentation, pricing, and 15 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 22.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/la-fraise-pro/la-fraise-pro-2026-10-11T110306.png
security:
- kind: domain-security
  name: La Fraise Pro Domain Security
  slug: la-fraise-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: la-fraise-pro
tags:
- Company
- Dental
- Healthcare
- Health Tech
- E-Signature
- Patient Engagement
- Software-as-a-Service
- France
- Practice Management
website: https://lafraise.pro
---
