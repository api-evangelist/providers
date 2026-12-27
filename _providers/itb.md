---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: ITB's campus-wide single sign-on, built on the Apereo CAS (Central Authentication Service) protocol and running on ITB's own host login.itb.ac.id. The CAS 2.0 and CAS 3.0 ticket-validation endpoints a
  name: ITB Single Sign-On (CAS)
  slug: sso-cas
- description: ITB's scholarly journal platform at journals.itb.ac.id, hosted on ITB's own domain and administered by ITB (OAI Identify returns repositoryName "ITB Journals" and adminEmail journal@itb.ac.id). It exp
  name: ITB Journals OAI-PMH
  slug: journals-oai
- description: ITB is a registered Crossref member through its Institute for Research and Community Services (LPPM), which registers the DOIs for the ITB journal titles published on journals.itb.ac.id. Member ID 361
  name: Crossref Membership (LPPM ITB)
  slug: crossref-membership
- description: ITB is registered in the Research Organization Registry as https://ror.org/00apj8t60 ("Bandung Institute of Technology", acronym ITB, Indonesian label "Institut Teknologi Bandung"). Verified live 2026
  name: ROR Registration
  slug: ror-registration
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/itb/security/itb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itb.ac.id/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/institut-teknologi-bandung/
- group: auth
  title: ''
  type: Authentication
  url: https://login.itb.ac.id/
- group: other
  title: ''
  type: ResearchRepository
  url: https://digilib.itb.ac.id/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/STEI-ITB
- group: company
  title: ''
  type: Blog
  url: https://itb.ac.id/berita
- group: design
  href: https://artifacts.apis.io/itb/conformance/itb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itb-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/itb/plans/itb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/itb/rate-limits/itb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/itb/finops/itb-finops.yml
  title: ''
  type: FinOps
  url: finops/itb-finops.yml
- group: other
  href: https://artifacts.apis.io/itb/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Institut Teknologi Bandung (ITB) is a public technical university in Bandung, Indonesia, and one of the country''s oldest and most selective engineering and science institutions. ITB publishes no developer portal, no API gateway, no API terms of service and no specification of any kind — api.itb.ac.id and data.itb.ac.id do not resolve, and no open-data portal was found. What it does operate, on its own domain and its own address space, are two protocol endpoints with no contract behind them: a campus-wide Apereo CAS single sign-on whose ticket-validation endpoints return machine-readable CAS XML, and an Open Journal Systems installation at journals.itb.ac.id that exposes a live, fully open OAI-PMH 2.0 data provider across twenty journal sets. Both are institution-operated; neither is institution-specified — the OJS software and its REST API are the Public Knowledge Project''s, and that REST API is credential-gated (403). ITB is additionally a registered Crossref member through
  its research institute LPPM (member 3613, DOI prefix 10.5614, 6,568 DOIs) and carries a ROR identifier. The Ganesha Digital Library repository is publicly browseable but its historical OAI-PMH and RSS endpoints stayed dead after a platform migration, and the library site lib.itb.ac.id now returns a database error. This profile records institution-operated surfaces with no institution-published contract, which is the honest result rather than a gap to be padded.'
finops:
- has_sources: true
  method: generated
  name: Bandung Institute of Technology Finops
  primary_unit: ''
  service_category: Education
  slug: itb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/itb.png
jsonld:
- class_count: 15
  name: Itb Context
  property_count: 2
  slug: itb-context
layout: provider
modified: '2026-09-16'
name: Bandung Institute of Technology
nav: Providers
network: true
overview: 'Bandung Institute of Technology is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Institute of Technology, and Research.


  The Bandung Institute of Technology catalog on APIs.io includes 1 JSON-LD context.


  Bandung Institute of Technology''s developer surface includes authentication, engineering blog, and 10 more developer resources.'
plans:
- name: Bandung Institute of Technology Plans Pricing
  plan_count: 2
  slug: itb-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Bandung Institute of Technology Rate Limits
  slug: itb-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 18.2
    contract_quality: 20.3
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itb/itb-2026-06-20T183631.png
security:
- kind: domain-security
  name: Bandung Institute of Technology Domain Security
  slug: itb-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: itb
tags:
- Education
- Higher Education
- University
- Institute of Technology
- Research
- Indonesia
- Southeast Asia
- Authentication
- SSO
- Scholarly Publishing
- OAI-PMH
- Digital Library
- Research Repository
- Identity Federation
website: https://itb.ac.id/
---
