---
access_model:
  confidence: high
  label: Free · open, no registration
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probed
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
    operation_distinctiveness: distinct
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The University of Reading's own SAML identity provider entity, registered in the UK Access Management Federation and published in eduGAIN. entityID https://reading.ac.uk/oala/metadata, OrganizationNam
  name: UK Access Management Federation Identity Provider Entity
  slug: uk-federation-idp
- description: The university's institutional identity plane. Tenant 4ffa3bc4-ecfc-48c0-9080-f5e43ff90e5f, whose OpenID Connect discovery document is public and complete at login.microsoftonline.com/reading.ac.uk/v2
  name: Microsoft Entra ID Tenant OpenID Connect Discovery
  slug: entra-id-tenant
- description: The University of Reading is a DataCite member — a fact about the institution, not a contract it operates. api.datacite.org/providers/pclw returns provider "University of Reading", symbol PCLW, organi
  name: DataCite Membership and DOI Prefixes
  slug: datacite-membership
- description: The university's entry in the Research Organization Registry, https://ror.org/05v62cm79 — machine-readable identity for the institution itself. The record carries domain reading.ac.uk, established 192
  name: ROR Organization Registration
  slug: ror-registration
- description: The university's public module (course) catalogue, an ASP.NET application the university runs itself at www.reading.ac.uk/modules. Browsable without a login by academic year and school — /modules/scho
  name: Module Catalogue
  slug: module-catalogue
- description: The Department of Meteorology's data server, metdata.reading.ac.uk, which publishes observations from the University of Reading Atmospheric Observatory — one of the longest continuous climatological r
  name: Meteorology Department Climate Data Services
  slug: met-climate-data
- description: 'The University of Reading runs an Elsevier Pure instance at reading.elsevierpure.com, with a staging sibling at reading-staging.elsevierpure.com. Both returned 401 on 2026-09-01 — the tenancy is real '
  name: Elsevier Pure Research Information System (tenant)
  slug: elsevier-pure-cris
- description: 'The university''s online reading list service, a Talis Aspire tenant at reading.rl.talis.com whose canonical institution URI is http://readinglists.reading.ac.uk/. Genuinely machine-readable: /index.js'
  name: Talis Aspire Online Reading Lists (tenant)
  slug: talis-aspire-reading-lists
- description: The library's catalogue, a SirsiDynix Enterprise tenant at rdg.ent.sirsidynix.net.uk/client/en_GB/library (200 on 2026-09-01), linked from the library's own catalogues page. Alongside it the library r
  name: SirsiDynix Enterprise Library Catalogue (tenant)
  slug: library-catalogue
- description: 'Student and staff timetabling at timetable.reading.ac.uk. Operator is the institution — the host is the university''s own registrable domain and the deployment is theirs — while the application itself '
  name: CMISGo Timetabling (gated)
  slug: timetable
- baseURL: https://centaur.reading.ac.uk/cgi/oai2
  baseurl_source: declared
  description: OAI-PMH 2.0 verbs served by the repository at /cgi/oai2.
  name: University of Reading OAI PMH API
  slug: university-of-reading-oai-pmh-api
- baseURL: https://centaur.reading.ac.uk/cgi/oai2
  baseurl_source: declared
  description: Read-only EPrints REST dataset listings served by the university's repositories.
  name: University of Reading Repository API
  slug: university-of-reading-repository-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/university-of-reading/capabilities/university-of-reading-capability-edges.yml
  title: University of Reading Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-reading-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.reading.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://centaur.reading.ac.uk/
- group: other
  title: ''
  type: ResearchData
  url: https://researchdata.reading.ac.uk/
- group: other
  title: ''
  type: OpenData
  url: https://metdata.reading.ac.uk/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.reading.ac.uk/modules/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.reading.ac.uk/library/using-the-library/catalogues
- group: other
  title: ''
  type: IdentityFederation
  url: http://mdq.ukfederation.org.uk/entities/%7Bsha1%7D57cf958ecb2c90e4fb339c8cf8a95dcee2d68101
- group: other
  title: ''
  type: AIPolicy
  url: https://www.reading.ac.uk/cqsd/artificial-intelligence
- group: build
  title: ''
  type: AITooling
  url: https://www.reading.ac.uk/digital-technology-services/ai-index-hub
- group: docs
  title: ''
  type: Documentation
  url: https://centaur.reading.ac.uk/information.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.reading.ac.uk/
- group: operate
  title: ''
  type: Support
  url: https://www.reading.ac.uk/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reading.ac.uk/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reading.ac.uk/about/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/school/university-of-reading/
- group: design
  href: https://artifacts.apis.io/university-of-reading/conformance/university-of-reading-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/university-of-reading-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-reading/authentication/university-of-reading-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-reading-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-reading/security/university-of-reading-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-reading-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-reading/security/university-of-reading-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-reading-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-reading/plans/university-of-reading-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-reading-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-reading/rate-limits/university-of-reading-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-reading-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-reading/finops/university-of-reading-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-reading-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-reading/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-reading/terms/university-of-reading-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-reading-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-reading/privacy/university-of-reading-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-reading-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/university-of-reading/ai-preferences/university-of-reading-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-reading-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-reading/data-license/university-of-reading-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-reading-data-license.yml
created: '2026-06-03'
description: 'The University of Reading is a public research university in Reading, England, founded in 1926 and ranked #172 in the QS World University Rankings 2025. Its programmable footprint is small, real, and almost entirely scholarly: two OAI-PMH 2.0 harvesting endpoints on its own hosts — CentAUR (64,458 research outputs) and the Research Data Archive — plus the read-only EPrints dataset listings beside them. Both were probed live on 2026-09-01 and both are fully open, with no key, no registration and no advertised rate limit. There is no developer portal, no api.reading.ac.uk, no open-data portal and no OpenAPI, AsyncAPI or apis.json document published by the university anywhere. The institution does operate an Azure API Management gateway on its own domain (esb-prod-api.reading.ac.uk) but publishes no route through it. Its strongest institution-operated machine-readable surface after the repositories is identity: a SAML entity in the UK Access Management Federation (entityID https://reading.ac.uk/oala/metadata,
  scoped reading.ac.uk and reading.edu.my) and a Microsoft Entra ID tenant whose OpenID Connect discovery document is public. It is a registered DataCite member (provider PCLW) and holds a ROR identifier. Almost everything else a reader might mistake for a Reading API is a vendor''s contract running under the university''s name — Elsevier Pure, Talis Aspire, SirsiDynix Enterprise, ProQuest Summon, Springshare LibGuides — and those are recorded here as tenant relationships, not as the university''s engineering.'
finops:
- has_sources: true
  method: generated
  name: University of Reading Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-reading-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-reading.png
jsonld:
- class_count: 15
  name: University Of Reading Context
  property_count: 6
  slug: university-of-reading-context
layout: provider
modified: '2026-09-01'
name: University of Reading
nav: Providers
network: true
overview: 'University of Reading publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including OAI PMH API, Repository API, and 10 more. Tagged areas include University, Higher Education, Education, Research, and Research Repository.


  The University of Reading catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Reading''s developer surface includes documentation, engineering blog, support, authentication, and 24 more developer resources.'
plans:
- name: University of Reading Plans Pricing
  plan_count: 2
  slug: university-of-reading-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: University of Reading Rate Limits
  slug: university-of-reading-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: University of Reading API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: university-of-reading-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 18.4
      score: 37.2
      weight: 0.15
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 58.3
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-reading/university-of-reading-2026-06-20T200222.png
security:
- kind: authentication
  name: University of Reading Authentication
  slug: university-of-reading-authentication
  summary_line: none/saml2/oidc · 4 schemes
- kind: domain-security
  name: University of Reading Domain Security
  slug: university-of-reading-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Reading Vulnerability Disclosure
  slug: university-of-reading-vulnerability-disclosure
  summary_line: no policy recorded
slug: university-of-reading
tags:
- University
- Higher Education
- Education
- Research
- Research Repository
- Research Data
- Open Access
- OAI-PMH
- Metadata
- Identity Federation
- Course Catalog
- Library
- Climate Data
- United Kingdom
- England
website: https://www.reading.ac.uk/
---
