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
- group: other
  href: https://artifacts.apis.io/universit-libre-de-bruxelles-ulb/hosts/universit-libre-de-bruxelles-ulb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/universit-libre-de-bruxelles-ulb-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ulb.be/en/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://support.ulb.be/en/web/support
- group: auth
  title: ''
  type: Security
  url: https://www.ulb.be/en/security
- group: build
  title: ''
  type: SDKs
  url: https://www.ulb.be/en/campus-life/libraries
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ulb.be/fr/gestion-des-risques/plans-de-secours-des-campus
- group: auth
  href: https://artifacts.apis.io/universit-libre-de-bruxelles-ulb/security/universit-libre-de-bruxelles-ulb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/universit-libre-de-bruxelles-ulb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ulb.be
- group: commercial
  href: https://artifacts.apis.io/universit-libre-de-bruxelles-ulb/terms/universit-libre-de-bruxelles-ulb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/universit-libre-de-bruxelles-ulb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/universit-libre-de-bruxelles-ulb/eligibility/universit-libre-de-bruxelles-ulb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/universit-libre-de-bruxelles-ulb-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/universit-libre-de-bruxelles-ulb/data-license/universit-libre-de-bruxelles-ulb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/universit-libre-de-bruxelles-ulb-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The university website provides no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.ulb.be
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Université Libre de Bruxelles (ULB) is a major public research university in Brussels, Belgium. It offers a wide range of undergraduate, graduate, and doctoral programs across sciences, humanities, law, and engineering. The university is known for its commitment to academic freedom, interdisciplinary research, and international collaboration. ULB provides numerous public APIs for its library services, course catalogs, and campus information, supporting developers and researchers in accessing educational resources programmatically.
image: https://www.ulb.be/uas/ulbout/LOGO/Logo-ULB.svg
layout: provider
modified: '2026-10-23'
name: Université Libre de Bruxelles (ULB)
nav: Providers
network: true
overview: 'Université Libre de Bruxelles (ULB) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, University, Education, Belgium, and Research.


  Université Libre de Bruxelles (ULB)''s developer surface includes support, pricing, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/universit-libre-de-bruxelles-ulb/universit-libre-de-bruxelles-ulb-2026-11-03T145435.png
security:
- kind: domain-security
  name: Université Libre de Bruxelles (ULB) Domain Security
  slug: universit-libre-de-bruxelles-ulb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: universit-libre-de-bruxelles-ulb
tags:
- Company
- University
- Education
- Belgium
- Research
- Public
website: https://www.ulb.be
---
