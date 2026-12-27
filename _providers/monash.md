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
    agentic_access: derived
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
  score: 2.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 2
  name: Monash University Agentic Access
  operation_count: 157
  slug: monash-agentic-access
  summary_line: 157 operations · 81 acting · 2 human-in-the-loop
api_count: 8
apis:
- description: Monash's federated login, published as a signed SAML 2.0 EntityDescriptor at https://idp.monash.edu.au/idp/shibboleth (HTTP 200, application/xml). Declares HTTP-POST and HTTP-Redirect SSO bindings, se
  name: Monash University Identity Provider (AAF Rapid IdP tenant)
  slug: idp
- description: A second Monash-operated SAML service provider, entityID https://hpc.erc.monash.edu.au/shibboleth, registered in the Australian Access Federation under Organization "Monash University". The entityID d
  name: Monash eResearch Center HPC ID (SAML Service Provider)
  slug: eresearch-hpc-sp
- description: 'Monash eResearch operates the Cloud Resource Allocation and Management System (CRAMS), an institutional portal for managing research cloud resource allocations. The host responds HTTP 200 with a real '
  name: CRAMS API (Cloud Resource Allocation and Management System)
  slug: crams
- description: Public documentation for the compute, storage, application and training services Monash eResearch runs, including the M3 and MonARCH HPC clusters. massive.org.au, www.massive.org.au and docs.massive.o
  name: Monash eResearch Documentation (M3 / MASSIVE)
  slug: eresearch-docs
- description: Monash's institutional research data repository, "Bridges", operating on the Figshare platform. bridges.monash.edu and monash.figshare.com both resolve as CNAMEs to figshare.com. The data, the collect
  name: Bridges — Monash Research Repository (Figshare tenant)
  slug: bridges
- description: Monash's research outputs, profiles and publication metadata portal, running on Elsevier Pure. research.monash.edu resolves as a CNAME chain to monash.elsevierpure.com and then to apac.prod.elsevierpu
  name: Monash Research Portal (Elsevier Pure tenant)
  slug: pure
- description: The official Monash course, unit and area-of-study catalog. The site is a Next.js application on Monash's own hostname, but its runtime configuration (window.__SITE_ENV_CONFIG__) points every data cal
  name: Monash University Handbook (CourseLoop tenant)
  slug: handbook
- description: 'Monash Library''s discovery layer. search.lib.monash.edu redirects to monash.primo.exlibrisgroup.com/discovery/search?vid=61MONASH_AU:MONUI — a Monash-specific view code on Ex Libris''s Primo platform. '
  name: Monash Library Discovery (Ex Libris Primo tenant)
  slug: library-discovery
artifact_total: 24
collections:
- collection_type: open
  name: Figshare altmetric API
  slug: open-monash-altmetric-api
- collection_type: open
  name: Figshare altmetric articles API
  slug: open-monash-articles-api
- collection_type: open
  name: Figshare altmetric authors API
  slug: open-monash-authors-api
- collection_type: open
  name: Figshare altmetric collections API
  slug: open-monash-collections-api
- collection_type: open
  name: Figshare altmetric institutions API
  slug: open-monash-institutions-api
- collection_type: open
  name: Figshare altmetric oauth API
  slug: open-monash-oauth-api
- collection_type: open
  name: Figshare altmetric other API
  slug: open-monash-other-api
- collection_type: open
  name: Figshare altmetric profiles API
  slug: open-monash-profiles-api
- collection_type: open
  name: Figshare altmetric projects API
  slug: open-monash-projects-api
- collection_type: open
  name: Figshare altmetric symplectic API
  slug: open-monash-symplectic-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.monash.edu/
- group: other
  href: https://artifacts.apis.io/monash/identity-federation/monash-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/monash-identity-federation.yml
- group: design
  href: https://artifacts.apis.io/monash/conformance/monash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monash-conformance.yml
- group: other
  title: ''
  type: ResearchComputing
  url: https://docs.erc.monash.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://bridges.monash.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://search.lib.monash.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://handbook.monash.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.monash.edu/ai/tools-training-and-resources/ai-policies-and-guidelines
- group: other
  title: ''
  type: Research
  url: https://research.monash.edu/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/monash-university
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/MonashStudentInnovation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/monash-university/
- group: auth
  href: https://artifacts.apis.io/monash/security/monash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monash/security/monash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monash-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/monash/plans/monash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monash/rate-limits/monash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monash-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monash/finops/monash-finops.yml
  title: ''
  type: FinOps
  url: finops/monash-finops.yml
- group: other
  href: https://artifacts.apis.io/monash/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Monash University is a public research university in Melbourne, Australia, and a member of the Group of Eight. Its genuinely institution-operated programmable footprint is small but real, and it is not where a company''s would be. Its three institution-operated surfaces all belong to Monash eResearch and all resolve into Monash''s own APNIC address space: the Cloud Resource Allocation and Management System (CRAMS) portal, a public documentation site for the M3/MASSIVE HPC estate, and a Shibboleth service provider federated through the Australian Access Federation. None of the three publishes an open specification, so Monash''s only evidenced domain-standard conformance (SAML, Shibboleth) rests on that one federation entry. The Monash-branded identity provider at idp.monash.edu.au looks like the strongest contract here and is not Monash''s: it CNAMEs to idp-cname.aaf.edu.au on Amazon address space, making it a tenant of AAF''s fully managed Rapid IdP. Everything else that looks
  like a Monash API is a vendor platform running under a Monash hostname: the Bridges research repository is Figshare (bridges.monash.edu is a CNAME to figshare.com), research.monash.edu is Elsevier Pure, the Handbook course catalog runs on CourseLoop, and library discovery is Ex Libris Primo. Those are recorded here as tenant relationships, not as Monash contracts. No central institutional developer portal, no open data portal, and no institution-operated OAI-PMH endpoint were found.'
finops:
- has_sources: true
  method: generated
  name: Monash University Finops
  primary_unit: ''
  service_category: Education
  slug: monash-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/monash.png
layout: provider
modified: '2026-08-19'
name: Monash University
nav: Providers
network: true
overview: 'Monash University is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Research, and Australia.


  Monash University''s developer surface includes GitHub presence and 17 more developer resources.'
plans:
- name: Monash University Plans Pricing
  plan_count: 2
  slug: monash-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Monash University Rate Limits
  slug: monash-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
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
  previous_composite: 12.8
  provenance:
    agentic_access: derived
    conformance: first-party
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
screenshot: https://apis.io/screenshots/monash/monash-2026-06-20T185718.png
security:
- kind: domain-security
  name: Monash University Domain Security
  slug: monash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Monash University Trust Center
  slug: monash-trust-center
  summary_line: ISO 27001, PCI DSS
slug: monash
tags:
- Education
- Higher Education
- University
- Research
- Australia
- Group of Eight
- Identity Federation
- Research Computing
- Research Repository
- Course Catalog
website: https://www.monash.edu/
---
