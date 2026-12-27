---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: 'Public-facing website of the Defense Technical Information Center describing DTIC services, products, and access programs. The site links to Discover, R&E Gateway, training, and registration but does '
  name: DTIC Website
  slug: defense-technical-information-center-website
- description: 'Search platform for DTIC''s collection of technical reports and other scientific and technical information assets. Discover offers faceted search, citation export, and document download for authorized '
  name: DTIC Discover
  slug: defense-technical-information-center-discover
- description: Authenticated portal for DoD researchers and registered users to access DTIC research and engineering resources, planning documents, and program information.
  name: DTIC Research and Engineering (R&E) Gateway
  slug: defense-technical-information-center-re-gateway
- description: Collaboration platform for DoD scientists, engineers, and program managers operated by DTIC for sharing knowledge, communities of practice, and project information.
  name: DoDTechSpace
  slug: defense-technical-information-center-dodtechspace
- description: Online portal that publishes records released under the Freedom of Information Act. Records are browsable and downloadable but there is no documented API.
  name: DTIC FOIA Reading Room
  slug: defense-technical-information-center-foia
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/defense-technical-information-center/plans/defense-technical-information-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/defense-technical-information-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/defense-technical-information-center/rate-limits/defense-technical-information-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/defense-technical-information-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/defense-technical-information-center/finops/defense-technical-information-center-finops.yml
  title: ''
  type: FinOps
  url: finops/defense-technical-information-center-finops.yml
- group: auth
  href: https://artifacts.apis.io/defense-technical-information-center/security/defense-technical-information-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defense-technical-information-center-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dod-dtic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defense-technical-information-center
- group: company
  title: ''
  type: Website
  url: https://www.dtic.mil
- group: docs
  title: ''
  type: Documentation
  url: https://www.dtic.mil/about-dtic
- group: company
  title: ''
  type: News
  url: https://www.dtic.mil/dtic-digest
- group: operate
  title: ''
  type: ContactUs
  url: https://www.dtic.mil/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dtic.mil/website-policies
- group: other
  title: ''
  type: FOIA
  url: https://www.dtic.mil/foia
created: '2024-12-25'
description: The Defense Technical Information Center (DTIC) is the U.S. Department of Defense field activity that acquires, manages, and disseminates scientific and technical information from DoD-funded research, development, test, and evaluation. DTIC operates a public Research and Engineering (R&E) Gateway, the Discover service for searching technical reports, the DoDTechSpace and Minsky natural-language platforms for defense researchers, and Dimensions for collaborative discovery. Most DTIC services require authentication tied to DoD or registered-user roles. DTIC does not publicly publish a developer API, though tools such as Dimensions and Minsky offer programmatic capabilities to authorized users.
finops:
- has_sources: false
  method: generated
  name: Defense Technical Information Center Finops
  primary_unit: request
  service_category: API
  slug: defense-technical-information-center-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defense-technical-information-center.png
layout: provider
modified: '2026-04-28'
name: Defense Technical Information Center
nav: Providers
network: true
overview: 'Defense Technical Information Center is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Defense, Department of Defense, DTIC, Federal Government, and Knowledge Management.


  Defense Technical Information Center''s developer surface includes documentation, product news, and 10 more developer resources.'
plans:
- name: Defense Technical Information Center Plans Pricing
  plan_count: 3
  slug: defense-technical-information-center-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Defense Technical Information Center Rate Limits
  slug: defense-technical-information-center-rate-limits
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 18.4
      score: 5.2
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Defense Technical Information Center Domain Security
  slug: defense-technical-information-center-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: defense-technical-information-center
tags:
- Defense
- Department of Defense
- DTIC
- Federal Government
- Knowledge Management
- Library
- Research
- Scientific and Technical Information
website: https://www.dtic.mil
---
