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
api_count: 1
apis:
- description: Free, anonymous, read-only remote MCP server (Streamable HTTP) over Callejear's French street catalog (2,192,808 streets, 34,935 communes). The docs page lists five tools - callejear_get_coverage, cal
  name: Callejear France MCP Server
  slug: callejear-france-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/callejear-fr/security/callejear-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/callejear-fr-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/callejear-fr/llms/callejear-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callejear-fr-llms.txt
- group: auth
  href: https://artifacts.apis.io/callejear-fr/well-known/callejear-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/callejear-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/callejear-fr/well-known/callejear-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callejear-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/callejear-fr/hosts/callejear-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callejear-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/callejear-fr/vendors/callejear-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callejear-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callejear-fr/security/callejear-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/callejear-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/callejear-fr/security/callejear-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callejear-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callejear.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://callejear.fr/mcp/
- group: operate
  title: ''
  type: Support
  url: https://callejear.fr/contact/
- group: company
  title: ''
  type: AboutUs
  url: https://callejear.fr/a-propos/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callejear.fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://callejear.fr/politique-de-confidentialite/
- group: other
  title: ''
  type: Methodology
  url: https://callejear.fr/methodologie/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://callejear.fr/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Habanacasta88
- group: commercial
  href: https://artifacts.apis.io/callejear-fr/terms/callejear-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/callejear-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/callejear-fr/privacy/callejear-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/callejear-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/callejear-fr/eligibility/callejear-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/callejear-fr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/callejear-fr/data-license/callejear-fr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/callejear-fr-data-license.yml
created: '2026-11-03'
description: Callejear.fr (also styled "Callejear Data Engine") is a French street-level directory covering 2,192,808 streets in 34,935 communes across metropolitan France and the overseas departments. Each street page combines property prices (DVF), a quality-of-life index, transport, shops and services (INSEE BPE), natural risks (Géorisques/GASPAR) and energy performance (ADEME DPE), built from official open data under Licence Ouverte 2.0. It is published non-professionally by a single editor, Yoel Castaño Peón (Barcelona), and offers a free, anonymous, read-only remote MCP server (Streamable HTTP, https://callejear.fr/api/mcp) listed in the MCP Registry as com.callejear/france.
image: https://callejear.fr/assets/og-image.png
layout: provider
modified: '2026-11-03'
name: Callejear.fr
nav: Providers
network: true
overview: 'Callejear.fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Data, Real Estate, Geospatial, and Addresses.


  Callejear.fr''s developer surface includes documentation, support, and 19 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 13.3
      score: 19.6
      weight: 0.15
    base: 19.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callejear-fr/callejear-fr-2026-12-08T195221.png
security:
- kind: domain-security
  name: Callejear.fr Domain Security
  slug: callejear-fr-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Callejear.fr Vulnerability Disclosure
  slug: callejear-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: callejear-fr
tags:
- Company
- Open Data
- Real Estate
- Geospatial
- Addresses
- France
- Quality Of Life
- MCP
website: https://callejear.fr/
---
