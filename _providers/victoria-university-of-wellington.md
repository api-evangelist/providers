---
access_model:
  confidence: high
  label: Free · no registration, no credential issued
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - plans
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: The university's Open Access institutional repository is a Figshare portal running on the institution's own vanity domain openaccess.wgtn.ac.nz, which CNAMEs to figshare.com, with wellington.figshare.
  name: Open Access Repository (Figshare tenancy)
  slug: open-access-repository-figshare
- description: 'Te Waharoa is the library''s discovery service, running on Ex Libris Primo backed by Alma on the institution''s own subdomain tewaharoa.victoria.ac.nz, which CNAMEs to victoria.primo.exlibrisgroup.com. '
  name: Te Waharoa Library Discovery (Ex Libris Primo / Alma tenancy)
  slug: te-waharoa-discovery
- description: Nuku is the university's brand for its learning-management system, an Instructure Canvas tenant at nuku.wgtn.ac.nz, which CNAMEs to wgtn-vanity.instructure.com. The Canvas REST API is present and live
  name: Nuku Learning Management (Instructure Canvas tenancy)
  slug: nuku-canvas-lms
- description: The university's research information system is Symplectic Elements at elements.wgtn.ac.nz, which CNAMEs to vuw.elements.symplectic.org. HTTP 401 to an anonymous request on 2026-08-30 — live, and gate
  name: Research Information System (Symplectic Elements tenancy)
  slug: symplectic-elements
- description: The university self-hosts a WSO2 Identity Server at auth-eis.vuw.ac.nz — no CNAME, resolving directly to 130.195.13.55 inside the institution's own address space — and it is the SAML issuer that front
  name: Enterprise Single Sign-On (WSO2 Identity Server)
  slug: enterprise-sso-wso2
- description: The registrar and student-records system at studentrecords.vuw.ac.nz. The sign-on RelayState /c/auth/SSB identifies it as Ellucian Banner Self-Service, and the host resolves directly to 130.195.15.120
  name: Student Records (Ellucian Banner Self-Service tenancy)
  slug: student-records-banner
- description: 'Production browser single sign-on for the university''s student-facing services federates to a Microsoft Entra ID tenant, cfe63e23-6951-427e-8683-bb84dcf1d20c, observed on the Nuku learning-management '
  name: Microsoft Entra ID Tenant (production browser sign-on)
  slug: entra-id-federation
- baseURL: https://www.wgtn.ac.nz/api/globalobject
  baseurl_source: declared
  conformant_ops: 4
  description: Anonymous read and harvesting surfaces of the institution's own repository.
  name: Victoria University of Wellington Research Repository API
  slug: victoria-university-of-wellington-researchrepository-api
- baseURL: https://www.wgtn.ac.nz/api/globalobject
  baseurl_source: declared
  description: Public website configuration served by the university's own CMS.
  name: Victoria University of Wellington Website API
  slug: victoria-university-of-wellington-website-api
- baseURL: https://openaccess.wgtn.ac.nz/
  baseurl_source: declared
  description: SAML 2.0 identity federation surfaces operated by the institution.
  name: Victoria University of Wellington Identity Federation API
  slug: victoria-university-of-wellington-identity-federation-api
artifact_total: 20
common:
- group: company
  title: ''
  type: Website
  url: https://www.wgtn.ac.nz/
- group: company
  title: ''
  type: Blog
  url: https://www.wgtn.ac.nz/news/rss
- group: operate
  title: ''
  type: Support
  url: https://www.wgtn.ac.nz/about/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wgtn.ac.nz/site-info/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wgtn.ac.nz/site-info
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/victoria-university-of-wellington/
- group: build
  title: Victoria University of Wellington — web UI toolkit and styles
  type: GitHubOrganization
  url: https://github.com/victoriauniversity
- group: build
  title: Wellington University Library — Figshare OAI-PMH proxy, LibGuides, DSpace
  type: SourceCode
  url: https://github.com/VUW-Library
- group: other
  title: Rāpoi HPC cluster documentation
  type: ResearchComputing
  url: https://vuw-research-computing.github.io/raapoi-docs/
- group: build
  title: VUW Research Computing — Rāpoi tools, metrics, ORCID harvesting
  type: SourceCode
  url: https://github.com/vuw-research-computing
- group: learn
  title: Public course catalogue, versioned by academic year
  type: CourseCatalog
  url: https://www.wgtn.ac.nz/courses
- group: learn
  title: Machine-readable index of 12,160 course-year pages
  type: x-course-sitemap
  url: https://www.wgtn.ac.nz/sitemap-courses.xml
- group: other
  title: Open Access institutional repository (Figshare tenancy)
  type: ResearchRepository
  url: https://openaccess.wgtn.ac.nz/
- group: build
  title: Te Waharoa discovery (Ex Libris Primo tenancy)
  type: LibraryCatalog
  url: https://tewaharoa.victoria.ac.nz/discovery/search?vid=64VUW_INST:VUWNUI
- group: other
  title: SAML 2.0 IdP metadata, registered in Tuakiri
  type: IdentityFederation
  url: https://idp.vuw.ac.nz/idp/shibboleth
- group: auth
  href: https://artifacts.apis.io/victoria-university-of-wellington/authentication/victoria-university-of-wellington-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/victoria-university-of-wellington-authentication.yml
- group: auth
  href: https://artifacts.apis.io/victoria-university-of-wellington/scopes/victoria-university-of-wellington-scopes.yml
  title: ''
  type: x-scopes
  url: scopes/victoria-university-of-wellington-scopes.yml
- group: design
  href: https://artifacts.apis.io/victoria-university-of-wellington/errors/victoria-university-of-wellington-errors.yml
  title: ''
  type: x-errors
  url: errors/victoria-university-of-wellington-errors.yml
- group: design
  href: https://artifacts.apis.io/victoria-university-of-wellington/lifecycle/victoria-university-of-wellington-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/victoria-university-of-wellington-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/victoria-university-of-wellington/conformance/victoria-university-of-wellington-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/victoria-university-of-wellington-conformance.yml
- group: other
  title: Institutional Repository — self-hosted DSpace 7.6.7 (institution-operated)
  type: ResearchRepository
  url: https://ir.wgtn.ac.nz/
- group: other
  title: Institution-operated OAI-PMH 2.0 base URL, 23,150 records
  type: x-oai-pmh
  url: https://ir.wgtn.ac.nz/oai/request?verb=Identify
- group: other
  title: OpenSearch 1.1 description for the institutional repository
  type: x-opensearch
  url: https://ir.wgtn.ac.nz/server/opensearch/service
- group: docs
  title: DSpace REST (HAL+JSON) root, anonymously readable
  type: APIReference
  url: https://ir.wgtn.ac.nz/server/api
- group: auth
  href: https://artifacts.apis.io/victoria-university-of-wellington/security/victoria-university-of-wellington-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/victoria-university-of-wellington-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/victoria-university-of-wellington/plans/victoria-university-of-wellington-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/victoria-university-of-wellington-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/victoria-university-of-wellington/rate-limits/victoria-university-of-wellington-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/victoria-university-of-wellington-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/victoria-university-of-wellington/finops/victoria-university-of-wellington-finops.yml
  title: ''
  type: FinOps
  url: finops/victoria-university-of-wellington-finops.yml
- group: other
  href: https://artifacts.apis.io/victoria-university-of-wellington/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/victoria-university-of-wellington/terms/victoria-university-of-wellington-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/victoria-university-of-wellington-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/victoria-university-of-wellington/privacy/victoria-university-of-wellington-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/victoria-university-of-wellington-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/victoria-university-of-wellington/data-license/victoria-university-of-wellington-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/victoria-university-of-wellington-data-license.yml
created: '2026-06-03'
description: 'Te Herenga Waka—Victoria University of Wellington is a public research university in Wellington, Aotearoa New Zealand, and it operates almost no programmable surface of its own. It publishes no developer portal, no API documentation, no API keys, no status page and no changelog. What it has instead is what most universities have: a federation of vendor platforms bought under its own name, and four surfaces it genuinely runs itself. The four are a self-hosted DSpace 7.6.7 institutional repository at ir.wgtn.ac.nz — no CNAME, its own address space, 23,150 records harvestable over its own keyless OAI-PMH 2.0 base URL in twelve metadata formats, with an anonymously readable DSpace REST root, an OpenSearch 1.1 description and FAIR Signposting link sets alongside it; an undocumented but public, keyless JSON configuration endpoint on its own website (www.wgtn.ac.nz/api/globalobject, HTTP 200, CORS open to all origins); a self-hosted WSO2 Identity Server at auth-eis.vuw.ac.nz that
  issues SAML for the student-records system and whose every discovery endpoint answers HTTP 403 behind a web application firewall — live and protected, not missing; and a SAML 2.0 Shibboleth Identity Provider at idp.vuw.ac.nz, entityID https://idp.vuw.ac.nz/idp/shibboleth, scope vuw.ac.nz, registered in the Tuakiri New Zealand Access Federation since 2012 with the REFEDS Research & Scholarship entity category and a REFEDS Sirtfi assurance certification. The repository and the identity federation entry are the institution''s most durable and most genuinely machine-readable assets, and both are classes of interface a university operates by definition rather than by purchase. Everything else programmable that carries the university''s name is a tenancy: the Open Access research repository is a SECOND, Figshare-hosted repository on the institution''s own openaccess.wgtn.ac.nz vanity domain (OAI-PMH set portal_771, DataCite repository FIGSHARE.VUW, 4,301 DOIs) — the university runs two repositories,
  one its own and one bought; Te Waharoa library discovery is an Ex Libris Primo/Alma deployment on tewaharoa.victoria.ac.nz whose SRU 1.2 endpoint is anonymously callable and returns MARCXML; Nuku is an Instructure Canvas tenant; the research information system is Symplectic Elements; and browser sign-on for student services federates to a Microsoft Entra ID tenant. The data in those systems is the university''s. The contracts are not, and none of them are saved here. A previous profile of this institution attributed Figshare''s generic v2 REST API to it as though the university had written it; that contract and the sixteen artifacts derived from it have been removed. The institution also runs three public GitHub organisations, of which only VUW Research Computing — documenting the Rāpoi HPC cluster — is currently active, and it publishes a 12,160-URL machine-readable course sitemap covering every course-year page. The registrar surface, where student-built course APIs appear at peer institutions,
  is a self-hosted Ellucian Banner Self-Service behind SAML with no public interface at all.'
examples:
- key_count: 8
  name: Victoria University of Wellington Globalobject Example
  slug: victoria-university-of-wellington-globalobject-example
- key_count: 6
  name: Victoria University of Wellington Ir Dspace Root
  slug: victoria-university-of-wellington-ir-dspace-root
finops:
- has_sources: true
  method: generated
  name: Victoria University of Wellington Finops
  primary_unit: ''
  service_category: Education
  slug: victoria-university-of-wellington-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/victoria-university-of-wellington.png
json_schemas:
- name: Te Herenga Waka Website Global Object
  property_count: 8
  slug: victoria-university-of-wellington-globalobject
jsonld:
- class_count: 16
  name: Victoria University Of Wellington Context
  property_count: 27
  slug: victoria-university-of-wellington-context
layout: provider
modified: '2026-08-30'
name: Victoria University of Wellington
nav: Providers
network: true
overview: 'Victoria University of Wellington publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Research Repository API, Website API, Identity Federation API, and 7 more. Tagged areas include University, Higher Education, Education, New Zealand, and Public Research University.


  The Victoria University of Wellington catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Victoria University of Wellington''s developer surface includes engineering blog, support, API reference, and 29 more developer resources.'
plans:
- name: Victoria University of Wellington Plans Pricing
  plan_count: 2
  slug: victoria-university-of-wellington-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Victoria University of Wellington Rate Limits
  slug: victoria-university-of-wellington-rate-limits
rules:
- authorship: derived
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Victoria University of Wellington API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 4
  slug: victoria-university-of-wellington-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 27.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.3
    catalog_earned_first_party: 0.0
    catalog_gap: 54.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 11.4
    contract_quality: 26.7
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 26.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/victoria-university-of-wellington/victoria-university-of-wellington-2026-06-20T201017.png
security:
- kind: authentication
  name: Victoria University of Wellington Authentication
  slug: victoria-university-of-wellington-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Victoria University of Wellington Domain Security
  slug: victoria-university-of-wellington-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: victoria-university-of-wellington
tags:
- University
- Higher Education
- Education
- New Zealand
- Public Research University
- Research
- Open Access
- Research Repository
- Institutional Repository
- OAI-PMH
- DSpace
- Library
- Course Catalog
- Identity Federation
- Research Computing
website: https://www.wgtn.ac.nz/
---
