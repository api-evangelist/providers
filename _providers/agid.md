---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SOAP interface definitions published by AgID for the exchange of protocolled electronic administrative documents between Areas of Homogeneous Organization (AOO mittente / AOO destinataria), part of Ag
  name: AgID Protocollo Comunicazione AOO (SOAP interface)
  slug: protocollo-comunicazione-aoo
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/agid/rules/agid-dati-semantic-schema-editor-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/agid-dati-semantic-schema-editor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/agid/conventions/agid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agid-conventions.yml
- group: design
  href: https://artifacts.apis.io/agid/lifecycle/agid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agid-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agid/errors/agid-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agid-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agid/conformance/agid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agid/well-known/agid-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agid-security.txt
- group: agent
  href: https://artifacts.apis.io/agid/well-known/agid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agid-well-known.yml
- group: other
  href: https://artifacts.apis.io/agid/hosts/agid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agid-hosts.yml
- group: other
  href: https://artifacts.apis.io/agid/vendors/agid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agid-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.agid.gov.it/en/intervention-areas/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.agid.gov.it/en/news/pdnd-guidelines-update
- group: auth
  href: https://artifacts.apis.io/agid/security/agid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agid/security/agid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agid.gov.it/it
- group: docs
  title: ''
  type: Guidelines
  url: https://www.agid.gov.it/it/linee-guida
- group: company
  title: ''
  type: Blog
  url: https://www.agid.gov.it/it/stampa-e-comunicazione
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgID
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agid.gov.it/it/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agid.gov.it/it/note-legali
- group: company
  title: ''
  type: Twitter
  url: https://x.com/AgidGov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agenzia-italia-digitale
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCxJmOWf__YcLgB19gy5dGQQ
- group: build
  title: ''
  type: Tools
  url: https://italia.github.io/api-oas-checker/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/teamdigitale/dati-semantic-schema-editor/blob/80bf9d6cfd2dc9b146401e990972a2a0d1943198/.spectral/rulesets/.openapirc.yml
- group: commercial
  href: https://artifacts.apis.io/agid/terms/agid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agid/privacy/agid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agid-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/agid/data-license/agid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agid-data-license.yml
created: '2026-10-09'
description: AgID (Agenzia per l'Italia Digitale) is the Italian government agency for digital innovation in the public administration, describing itself as "innovazione al servizio della PA e dei cittadini. Regolamentazione e certificazioni digitali." It publishes national technical guidelines (Linee Guida), oversees accessibility, open data and open-source reuse, and maintains public repositories under the AgID GitHub organization. It surfaced via the API Evangelist harvest backlog through a Spectral ruleset for Italian OpenAPI guidelines (the Italian OpenAPI Checker).
image: https://www.agid.gov.it/sites/agid/files/2024-04/logo-agid.svg
layout: provider
modified: '2026-10-09'
name: AgID (Agenzia per l'Italia Digitale)
nav: Providers
network: true
overview: 'AgID (Agenzia per l''Italia Digitale) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Public Sector, Italy, and Digital Transformation.


  The AgID (Agenzia per l''Italia Digitale) catalog on APIs.io includes 1 Spectral governance ruleset.


  AgID (Agenzia per l''Italia Digitale)''s developer surface includes engineering blog, YouTube channel, tooling, and 24 more developer resources.'
plans:
- name: AgID (Agenzia per l'Italia Digitale) Plans Pricing
  plan_count: 0
  slug: agid-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: AgID (Agenzia per l'Italia Digitale) Rate Limits
  slug: agid-rate-limits
rules:
- authorship: provider
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AgID (Agenzia per l'Italia Digitale) — dati semantic schema editor rules
  rule_count: 50
  severity_counts:
    error: 23
    hint: 11
    info: 4
    warn: 12
  slug: agid-dati-semantic-schema-editor-spectral-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.81
      facet: regulatory
      mean: 13.3
      score: 25.4
      weight: 0.15
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.88
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.0
    catalog_earned_first_party: 18.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 59.1
    contract_quality: 28.6
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 30.9
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agid/agid-2026-10-11T135820.png
security:
- kind: authentication
  name: AgID (Agenzia per l'Italia Digitale) Authentication
  slug: agid-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgID (Agenzia per l'Italia Digitale) Domain Security
  slug: agid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgID (Agenzia per l'Italia Digitale) Vulnerability Disclosure
  slug: agid-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agid
tags:
- Company
- Government
- Public Sector
- Italy
- Digital Transformation
- Guidelines
- Spectral
website: https://www.agid.gov.it/it
---
