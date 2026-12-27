---
access_model:
  confidence: high
  label: Free · Affiliation-gated, no self-serve signup
  onboarding: approval
  pricing: free
  public: false
  source:
  - conformance
  - plans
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
- description: UON's institutional identity provider, publishing machine-readable SAML 2.0 metadata at a stable URL. entityID https://idp.newcastle.edu.au/idp/shibboleth, shibmd:Scope newcastle.edu.au, SingleSignOnS
  name: University of Newcastle Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: identity-federation
- description: A self-hosted XNAT 1.9.1.1 imaging-informatics platform operated by the university with the Hunter Medical Research Institute, running on UON's own AWS estate in ap-southeast-2 behind the prod-xnat-hm
  name: University of Newcastle XNAT Imaging Informatics Platform
  slug: xnat-imaging
- description: The university's open-access institutional repository and research-data store, running on the Figshare platform at openresearch.newcastle.edu.au. This is a genuine institutional fact and one of the fe
  name: Open Research Newcastle (Figshare) — TENANT
  slug: open-research-figshare
- description: 'The university''s program and course handbook, served from handbook.newcastle.edu.au on the CourseLoop platform. Machine-readable to the extent that it publishes a sitemap index whose child enumerates '
  name: University of Newcastle Course Handbook (CourseLoop) — TENANT
  slug: course-handbook-courseloop
- description: UON's learning management system, an Instructure Canvas tenancy reachable both at canvas.newcastle.edu.au and at newcastle.instructure.com, which return the same page byte for byte. Canvas ships a wel
  name: University of Newcastle Canvas LMS (Instructure) — TENANT
  slug: canvas-lms
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.newcastle.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.newcastle.edu.au/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://xnat.newcastle.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://openresearch.newcastle.edu.au/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://handbook.newcastle.edu.au/
- group: other
  title: ''
  type: Policies
  url: https://policies.newcastle.edu.au/
- group: docs
  title: University of Newcastle Library Guides (Springshare LibGuides — tenant)
  type: Documentation
  url: https://libguides.newcastle.edu.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/university-of-newcastle-research
- group: design
  href: https://artifacts.apis.io/uon/conformance/uon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/uon/security/uon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uon-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/uon/plans/uon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uon/rate-limits/uon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uon/finops/uon-finops.yml
  title: ''
  type: FinOps
  url: finops/uon-finops.yml
- group: other
  href: https://artifacts.apis.io/uon/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Newcastle (UON) is a public research university in Callaghan and Newcastle, New South Wales, ranked #179 in the QS World University Rankings order used by this cohort. It is a federation of buyers rather than an API producer: there is no central developer portal and no institutional API gateway — api.newcastle.edu.au, apis.newcastle.edu.au, developer.newcastle.edu.au, data.newcastle.edu.au and status.newcastle.edu.au all fail to resolve — and UON publishes no OpenAPI description for anything. What it genuinely operates is small and specific: a Shibboleth identity provider at idp.newcastle.edu.au serving live SAML 2.0 metadata under its own entityID and scope, registered in the Australian Access Federation; and a self-hosted XNAT 1.9.1.1 imaging-informatics platform at xnat.newcastle.edu.au, run with the Hunter Medical Research Institute on the university''s own AWS estate, whose REST API answers on UON''s host and is registered as a SAML service provider in
  the same federation. UON also holds two DataCite repository clients in its own name, ARDCX.UON and UONAU.FIGSHARE. Everything else that looks programmable is a tenancy on someone else''s platform and is recorded as such, never as UON engineering: Open Research Newcastle is a Figshare tenancy, the course handbook is a CourseLoop tenancy, the learning management system is an Instructure Canvas tenancy, library guides are Springshare, site search is Squiz Funnelback, the student portal is PeopleSoft behind Okta, and the service desk is Oracle B2C Service. This profile was corrected on 2026-08-30: ten OpenAPI documents previously held here were Figshare''s generic api.figshare.com/v2 contract, not the university''s, and were removed along with everything derived from them.'
finops:
- has_sources: true
  method: generated
  name: University of Newcastle Australia Finops
  primary_unit: ''
  service_category: Education
  slug: uon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uon.png
layout: provider
modified: '2026-08-30'
name: University of Newcastle Australia
nav: Providers
network: true
overview: 'University of Newcastle Australia is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Research, and Australia.


  University of Newcastle Australia''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: University of Newcastle Australia Plans Pricing
  plan_count: 2
  slug: uon-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: University of Newcastle Australia Rate Limits
  slug: uon-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 12.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 11.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uon/uon-2026-06-20T200428.png
security:
- kind: domain-security
  name: University of Newcastle Australia Domain Security
  slug: uon-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uon
tags:
- University
- Higher Education
- Education
- Research
- Australia
- New South Wales
- Identity Federation
- SAML
- Shibboleth
- Research Computing
- Medical Imaging
- Research Repository
- Course Catalog
- DataCite
- Tenants
website: https://www.newcastle.edu.au/
---
