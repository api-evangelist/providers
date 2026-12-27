---
access_model:
  confidence: high
  label: Free · No signup, no key
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probes
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bristol operates its own Shibboleth identity provider at idp.bris.ac.uk, publishing SAML 2.0 metadata anonymously at /idp/shibboleth (200, application/xml, 5,990 bytes) and registered in the UK Access
  name: University of Bristol Identity Provider (Shibboleth / SAML 2.0)
  slug: idp-shibboleth
- description: data.bris is the University of Bristol's own research data repository — institution-built and institution-hosted, not a Figshare, Dataverse or DSpace tenancy. DataCite lists it as client BL.BRISTOL, "
  name: data.bris Research Data Repository
  slug: data-bris-research-data-repository
- description: TENANT RELATIONSHIP, NOT A BRISTOL CONTRACT. Bristol runs Elsevier Pure as its research information system, and Pure's product API answers on Bristol's own host at research-information.bris.ac.uk/ws/a
  name: Elsevier Pure Web Services (University of Bristol tenancy)
  slug: pure-web-services
- description: TENANT RELATIONSHIP, NOT A BRISTOL CONTRACT. Bristol's library discovery layer is an OCLC WorldCat Discovery tenancy at bris.on.worldcat.org — an institution-specific subdomain on the vendor's platfor
  name: University of Bristol Library Discovery (OCLC WorldCat Discovery)
  slug: library-discovery-worldcat
- baseURL: https://research-information.bris.ac.uk/ws/oai
  baseurl_source: declared
  description: OpenArchives Initiative Protocol for Metadata Harvesting 2.0 verbs.
  name: University of Bristol OAI PMH API
  slug: university-of-bristol-oai-pmh-api
artifact_total: 12
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bristol.ac.uk/news/
- group: company
  title: ''
  type: Website
  url: https://www.bristol.ac.uk/
- group: start
  title: ''
  type: Portal
  url: https://research-information.bris.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://research-information.bris.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://data.bris.ac.uk/datasets/
- group: other
  title: ''
  type: OpenData
  url: https://data.bris.ac.uk/datasets/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.bris.ac.uk/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.ukfederation.org.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://bris.on.worldcat.org/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.bristol.ac.uk/bilt/sharing-practice/guides/guidance-on-ai/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.bristol.ac.uk/academic-quality/pg/ai-tools-and-thesis-writing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uob-hpc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cs-uob
- group: docs
  title: ''
  type: Documentation
  url: https://www.bristol.ac.uk/staff/researchers/data/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bristol.ac.uk/web/policies/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bristol.ac.uk/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bristol.ac.uk/it-services/advice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-bristol/
- group: design
  href: https://artifacts.apis.io/university-of-bristol/conformance/university-of-bristol-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/university-of-bristol-domain-standards.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bristol/authentication/university-of-bristol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-bristol-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-bristol/lifecycle/university-of-bristol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-bristol-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bristol/security/university-of-bristol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-bristol-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bristol/plans/university-of-bristol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-bristol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-bristol/rate-limits/university-of-bristol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-bristol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bristol/finops/university-of-bristol-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-bristol-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-bristol/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/university-of-bristol/privacy/university-of-bristol-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-bristol-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/university-of-bristol/ai-preferences/university-of-bristol-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-bristol-ai-preferences.yml
created: '2026-06-03'
description: 'The University of Bristol is a public research university in Bristol, United Kingdom, and a member of the Russell Group. Its programmable footprint is small, real, and mostly indirect: it operates no developer portal, no open-data platform and no central API programme, and api.bris.ac.uk, developer.bristol.ac.uk, timetable.bristol.ac.uk and status.bristol.ac.uk do not resolve. The one institution-operated, keyless, machine-readable API surface found is the University of Bristol Research Portal OAI-PMH 2.0 endpoint at research-information.bris.ac.uk, which advertises 590,974 records across 3,878 sets in seven metadata formats including the OpenAIRE CERIF 1.2 profile, with no authentication — although its mandatory Identify verb returns HTTP 500. Beyond it, Bristol operates a Shibboleth SAML 2.0 identity provider registered in the UK Access Management Federation since 2010 and asserting REFEDS Research & Scholarship, and data.bris, its own research data repository, which has
  minted 1,552 DataCite DOIs under the institution''s own prefix 10.5523/bris since 2012. Everything else that looks like a Bristol API is a vendor''s contract running under Bristol''s name — Elsevier Pure for the research portal''s /ws/api web services, OCLC WorldCat Discovery for library search. Those relationships are recorded here as tenant surfaces; the vendors'' contracts are not.'
examples:
- key_count: 7
  name: University of Bristol Oai Pmh Examples
  slug: university-of-bristol-oai-pmh-examples
finops:
- has_sources: true
  method: generated
  name: University of Bristol Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-bristol-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-bristol.png
layout: provider
modified: '2026-10-06'
name: University of Bristol
nav: Providers
network: true
overview: 'University of Bristol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including OAI PMH API, and 4 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The University of Bristol catalog on APIs.io includes 1 Spectral governance ruleset.


  University of Bristol''s developer surface includes engineering blog, developer portal, documentation, support, authentication, and 23 more developer resources.'
plans:
- name: University of Bristol Plans Pricing
  plan_count: 2
  slug: university-of-bristol-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: University of Bristol Rate Limits
  slug: university-of-bristol-rate-limits
rules:
- authorship: derived
  effective_rule_count: 8
  extends: []
  name: University of Bristol — oai pmh rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 2
  slug: university-of-bristol-oai-pmh-spectral-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 27.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 0.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 11.4
    contract_quality: 19.6
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-bristol/university-of-bristol-2026-06-20T200140.png
security:
- kind: authentication
  name: University of Bristol Authentication
  slug: university-of-bristol-authentication
  summary_line: none/apiKey/saml · 0 schemes
- kind: domain-security
  name: University of Bristol Domain Security
  slug: university-of-bristol-domain-security
  summary_line: TLSv1.3 · DMARC
slug: university-of-bristol
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Research Data
- Research Repository
- Metadata Harvesting
- OAI-PMH
- Identity Federation
- Open Data
website: https://www.bristol.ac.uk/
---
