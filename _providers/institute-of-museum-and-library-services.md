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
api_count: 1
apis:
- description: The IMLS Data Catalog provides public access to IMLS grants data and museum information through an API, enabling researchers and developers to access grant information, museum locations, and program d
  name: IMLS Data Catalog API
  slug: imls-data-catalog
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/institute-of-museum-and-library-services/hosts/institute-of-museum-and-library-services-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/institute-of-museum-and-library-services-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imls.gov/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.imls.gov/news/imls-ala
- group: start
  title: ''
  type: GettingStarted
  url: https://www.imls.gov/issues/national-initiatives/museums-libraries-and-21st-century-skills/getting-started
- group: commercial
  href: https://artifacts.apis.io/institute-of-museum-and-library-services/plans/institute-of-museum-and-library-services-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/institute-of-museum-and-library-services-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/institute-of-museum-and-library-services/rate-limits/institute-of-museum-and-library-services-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/institute-of-museum-and-library-services-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/institute-of-museum-and-library-services/finops/institute-of-museum-and-library-services-finops.yml
  title: ''
  type: FinOps
  url: finops/institute-of-museum-and-library-services-finops.yml
- group: auth
  href: https://artifacts.apis.io/institute-of-museum-and-library-services/security/institute-of-museum-and-library-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/institute-of-museum-and-library-services-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/imls
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-imls
- group: company
  title: ''
  type: Website
  url: https://www.imls.gov/
- group: operate
  title: ''
  type: Support
  url: https://www.imls.gov/contact
- group: company
  title: ''
  type: Blog
  url: https://www.imls.gov/blog
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI or other machine‑readable contract discovered despite probing known API host.
  evidence:
  - status: 0
    url: https://api.imls.gov/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-12-03'
description: The Institute of Museum and Library Services (IMLS) is an independent federal agency that advances, supports, and empowers America's museums, libraries, and related organizations through grantmaking, research, and policy development. IMLS provides data access to grant and museum information through its APIs. It administers the nation's primary source of federal support for public libraries, museums, and related cultural institutions, offering competitive grants, conducting research, and delivering data-driven insights. The agency maintains extensive data collections on grant awards, library services, museum collections, and cultural programs, which are made publicly available via open data portals and APIs for developers, researchers, and policymakers to explore and integrate into applications and analyses.
finops:
- has_sources: false
  method: generated
  name: Institute of Museum and Library Services Finops
  primary_unit: request
  service_category: API
  slug: institute-of-museum-and-library-services-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/institute-of-museum-and-library-services.png
layout: provider
modified: '2026-04-28'
name: Institute of Museum and Library Services
nav: Providers
network: true
overview: 'Institute of Museum and Library Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Grants, Library, Museums, and Education.


  Institute of Museum and Library Services'' developer surface includes getting-started guide, support, engineering blog, and 10 more developer resources.'
plans:
- name: Institute of Museum and Library Services Plans Pricing
  plan_count: 3
  slug: institute-of-museum-and-library-services-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Institute of Museum and Library Services Rate Limits
  slug: institute-of-museum-and-library-services-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 18.4
      score: 8.1
      weight: 0.15
    base: 15.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/institute-of-museum-and-library-services/institute-of-museum-and-library-services-2026-10-11T185955.png
security:
- kind: domain-security
  name: Institute of Museum and Library Services Domain Security
  slug: institute-of-museum-and-library-services-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: institute-of-museum-and-library-services
tags:
- Federal Government
- Grants
- Library
- Museums
- Education
website: https://www.imls.gov/
---
