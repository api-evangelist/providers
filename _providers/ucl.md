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
api_count: 6
apis:
- description: UCL Discovery is UCL's open-access institutional repository of research outputs, running EPrints on UCL's own registrable domain, and it exposes an OAI-PMH 2.0 metadata-harvesting endpoint at discover
  name: UCL Discovery — OAI-PMH
  slug: discovery-oai
- description: The UCL Research Data Repository is UCL's institutional data repository, used to deposit, archive, publish and mint DOIs for research datasets. The data, the curation policy and the DOI prefix (10.552
  name: UCL Research Data Repository (Figshare tenancy)
  slug: research-data-repository
- description: UCL Profiles is UCL's public research-information and researcher-profile directory, successor to the IRIS research portal (iris.ucl.ac.uk now redirects to it). It is a Symplectic Elements Discovery te
  name: UCL Profiles / IRIS (Symplectic Elements tenancy)
  slug: profiles
- description: 'UCL Library Services runs its catalog and discovery layer on Ex Libris Primo VE, at an institution-specific view on Ex Libris'' shared host: ucl.primo.exlibrisgroup.com with vid=44UCL_INST:UCL_VU2. The'
  name: UCL Library Discovery (Ex Libris Primo VE tenancy)
  slug: library-discovery
- description: 'UCL''s website and module-catalogue search runs on Funnelback (Squiz) at search2.ucl.ac.uk, on UCL''s own registrable domain. It is the only surface in this profile that returns a machine-readable JSON '
  name: UCL site search (Funnelback tenancy)
  slug: site-search
- description: UCL is a registered Identity Provider in the UK Access Management Federation (Jisc), and by extension in eduGAIN. Its SAML metadata is published in the federation's machine-readable aggregate under en
  name: UCL Identity Provider — UK Access Management Federation
  slug: identity-federation
artifact_total: 10
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/uclapi/uclapi/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/uclapi/uclapi/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/uclapi/uclapi/blob/master/CONTRIBUTING.md
- group: company
  title: ''
  type: Website
  url: https://www.ucl.ac.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UCL
- group: build
  title: ''
  type: GitHub
  url: https://github.com/uclapi
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/uclapi/uclapi
- group: commercial
  title: MIT
  type: License
  url: https://github.com/uclapi/uclapi/blob/master/LICENSE
- group: other
  title: UCL Discovery (open access, institution-operated)
  type: ResearchRepository
  url: https://discovery.ucl.ac.uk/
- group: other
  title: UCL Research Data Repository (Figshare tenancy)
  type: ResearchRepository
  url: https://rdr.ucl.ac.uk/
- group: build
  title: UCL Library Discovery (Ex Libris Primo VE tenancy)
  type: LibraryCatalog
  url: https://ucl.primo.exlibrisgroup.com/discovery/search?vid=44UCL_INST:UCL_VU2
- group: learn
  title: UCL Module Catalogue
  type: CourseCatalog
  url: https://www.ucl.ac.uk/module-catalogue/
- group: other
  title: UK Access Management Federation metadata (entityID https://shib-idp.ucl.ac.uk/shibboleth)
  type: IdentityFederation
  url: http://metadata.ukfederation.org.uk/ukfederation-metadata.xml
- group: other
  title: UCL Research Computing documentation (Myriad, Kathleen)
  type: ResearchComputing
  url: https://www.rc.ucl.ac.uk/docs/
- group: other
  title: UCL Centre for Advanced Research Computing
  type: ResearchComputing
  url: https://www.ucl.ac.uk/advanced-research-computing
- group: other
  title: UCL Generative AI Hub
  type: AIPolicy
  url: https://www.ucl.ac.uk/teaching-learning/generative-ai-hub
- group: operate
  title: ''
  type: Support
  url: https://www.ucl.ac.uk/isd/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ucl.ac.uk/library/open-science-research-support/research-data-management
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ucl.ac.uk/legal-services/privacy
- group: other
  title: ''
  type: DataProtection
  url: https://www.ucl.ac.uk/data-protection/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/ucl-api
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/uclapi
- group: design
  href: https://artifacts.apis.io/ucl/conformance/ucl-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ucl-education-standards-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ucl/security/ucl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ucl-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ucl/plans/ucl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ucl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ucl/rate-limits/ucl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ucl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ucl/finops/ucl-finops.yml
  title: ''
  type: FinOps
  url: finops/ucl-finops.yml
- group: other
  href: https://artifacts.apis.io/ucl/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'University College London (UCL) is a public research university in London, United Kingdom, and a member of the Russell Group. UCL is the clearest illustration in this cohort of why a university is a federation of buyers rather than a producer of APIs. Its flagship developer surface, UCL API (uclapi.com) — a student-built, ISD-backed, open-source, OAuth2-secured platform exposing room bookings, timetables, staff search, desktop and study-space availability and workspaces — was genuinely UCL''s own engineering, and as of 2026-08-19 its entire estate is gone: uclapi.com, api.uclapi.com, docs.uclapi.com and status.uclapi.com all fail to complete a TCP connection on either port 80 or 443. The source repository remains public and unarchived (github.com/uclapi/uclapi, last pushed 2026-05-06); the OpenAPI repository was archived in 2021. What remains is almost entirely bought, not built. UCL Discovery, the open-access institutional repository, is the one institution-operated machine-readable
  surface left standing: EPrints on UCL''s own domain with an OAI-PMH endpoint, currently behind a Cloudflare challenge. Everything else is a tenancy — the UCL Research Data Repository is Figshare (rdr.ucl.ac.uk CNAMEs to figshare.com, UCL''s data addressed as institution=549 on Figshare''s shared host), UCL Profiles is Symplectic Elements (profiles.ucl.ac.uk CNAMEs to ucl.discovery.symplectic.org), library discovery is Ex Libris Primo VE, site search is Funnelback, and even UCL''s UK Access Management Federation identity provider — the one class of surface a university is supposed to operate by definition — resolves its SAML SSO to OpenAthens rather than to a UCL host. UCL owns the entityID, the ucl.ac.uk scope and the DataCite DOI prefix 10.5522; vendors run the services underneath them. No central developer portal, no open data portal and no publicly callable institution-operated API were found in this pass.'
finops:
- has_sources: true
  method: generated
  name: UCL Finops
  primary_unit: ''
  service_category: Education
  slug: ucl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ucl.png
layout: provider
modified: '2026-08-19'
name: UCL
nav: Providers
network: true
overview: 'UCL is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, United Kingdom, and London.


  UCL''s developer surface includes GitHub presence, support, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: UCL Plans Pricing
  plan_count: 2
  slug: ucl-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: UCL Rate Limits
  slug: ucl-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 18.4
      score: 10.6
      weight: 0.15
    - against: base
      contribution: 3.35
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 16.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 5.2
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  open_source:
    applies: true
    score: 50.0
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ucl/ucl-2026-06-20T195940.png
security:
- kind: domain-security
  name: UCL Domain Security
  slug: ucl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ucl
tags:
- Education
- Higher Education
- University
- United Kingdom
- London
- Russell Group
- Research
- Open Access
- Research Data
- Research Repository
- Library
- Identity Federation
- Research Computing
- Course Catalog
website: https://www.ucl.ac.uk/
---
