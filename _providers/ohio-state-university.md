---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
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
api_count: 1
apis:
- description: CKAN 2.10.10 open data portal operated by Ohio State's Center for Human Resource Research. The full CKAN Action API is public for read (status_show, package_list, package_show, datastore search) and c
  name: CHRR Open Data Portal (CKAN)
  slug: chrr-ckan
- description: Institution-wide web authentication and authorization operated by the Office of Technology and Digital Innovation on Shibboleth, supporting SAML 2.0 with Redirect and POST SSO/SLO bindings and SOAP EC
  name: Web Single Sign-On (Shibboleth Identity Provider)
  slug: websso
- description: Ohio State's SAML 2.0 Identity Provider as published in the InCommon Federation metadata aggregate, retrievable per-entity over the InCommon MDQ service. The signed EntityDescriptor carries Organizati
  name: InCommon Federation IdP Metadata
  slug: incommon-idp-metadata
- description: REST API for the Knowledge Bank, Ohio State University Libraries' DSpace 7.6 institutional repository. Exposes communities, collections, items and bitstreams as HAL JSON. Verified live 2026-09-01 retu
  name: Knowledge Bank DSpace REST API
  slug: kb-rest
- description: 'OAI-PMH 2.0 metadata harvesting endpoint for the Knowledge Bank institutional repository, supporting the standard verbs over Dublin Core and other formats. Verified live 2026-09-01: repositoryName "Th'
  name: Knowledge Bank OAI-PMH Interface
  slug: kb-oai
- description: Library discovery for Ohio State University Libraries, delivered on Ex Libris Primo VE through the OhioLINK consortium (view 01OHIOLINK_OSU). Recorded as a tenancy because the collection and the insti
  name: Library Discovery (Ex Libris Primo VE)
  slug: primo-discovery
- description: Ohio State's Canvas learning management system tenancy, branded Carmen. Canvas exposes an LTI-capable REST API, but that contract is Instructure's and every course-scoped call requires an Ohio State a
  name: Canvas LMS Tenancy
  slug: canvas-lms
- description: 'The Ohio State University is a DataCite direct member, provider symbol GVUZ, active, linked to ROR https://ror.org/00rs6vg23 and created 2025-06-18. It operates one registered repository, gvuz.dcavye '
  name: DataCite Membership (GVUZ)
  slug: datacite-membership
- description: The Ohio State University Libraries is Crossref member 7412 with 4,927 registered DOIs, covering the journals and scholarly series the Libraries publishes. Verified live 2026-09-01 through the Crossre
  name: Crossref Membership (member 7412)
  slug: crossref-membership
- description: The Ohio State University is registered in the Research Organization Registry as https://ror.org/00rs6vg23, the identifier DataCite's provider record for Ohio State points at. Separate ROR records exi
  name: ROR Registration
  slug: ror
- baseURL: https://content.osu.edu/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Course and section search against the Student Information System term data.
  name: Ohio State University Classes API
  slug: ohio-state-university-classes-api
- baseURL: https://content.osu.edu/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Public campus events feed.
  name: Ohio State University Events API
  slug: ohio-state-university-events-api
artifact_total: 25
common:
- group: company
  title: ''
  type: Website
  url: https://www.osu.edu/
- group: company
  title: ''
  type: Blog
  url: https://news.osu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osulibraries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-ohio-state-university/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://it.osu.edu/privacy
- group: learn
  title: ''
  type: CourseCatalog
  url: https://classes.osu.edu/
- group: other
  title: ''
  type: OpenData
  url: https://data.chrr.ohio-state.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://kb.osu.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://search.library.osu.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://mdq.incommon.org/entities/urn%3Amace%3Aincommon%3Aosu.edu
- group: other
  title: ''
  type: AIPolicy
  url: https://ohiostateresearch.knowledgebase.co/article/artificial-intelligence-40;ai-41;-in-research-guidelines-126.html
- group: build
  title: ''
  type: AITooling
  url: https://ai.osu.edu/resources-buckeyes/approved-ai-tools
- group: auth
  href: https://artifacts.apis.io/ohio-state-university/authentication/ohio-state-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohio-state-university-authentication.yml
- group: design
  href: https://artifacts.apis.io/ohio-state-university/conformance/ohio-state-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohio-state-university-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ohio-state-university/security/ohio-state-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohio-state-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ohio-state-university/plans/ohio-state-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohio-state-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ohio-state-university/rate-limits/ohio-state-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ohio-state-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ohio-state-university/finops/ohio-state-university-finops.yml
  title: ''
  type: FinOps
  url: finops/ohio-state-university-finops.yml
- group: other
  href: https://artifacts.apis.io/ohio-state-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/ohio-state-university/privacy/ohio-state-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ohio-state-university-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/ohio-state-university/ai-preferences/ohio-state-university-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ohio-state-university-ai-preferences.yml
created: '2026-06-03'
description: 'The Ohio State University is a large public land-grant research university in Columbus, Ohio, United States. It operates no central developer portal and publishes no OpenAPI, no API key programme and no developer documentation for any of its surfaces. What it does operate, verified live on 2026-09-01, is a small set of genuinely institution-run programmable surfaces: an unauthenticated JSON class-search and campus-events API at content.osu.edu/v2 that identifies itself as "OSU Mobile API v2" and backs the public class search at classes.osu.edu; a CKAN 2.10.10 open data portal at data.chrr.ohio-state.edu run by the Center for Human Resource Research, which mints its own DataCite DOIs under prefix 10.82271; and an institution-wide Shibboleth SAML 2.0 Identity Provider published in the InCommon Federation under entityID urn:mace:incommon:osu.edu with REFEDS Research and Scholarship and SIRTFI assurance. Everything else that looks like an Ohio State API is a vendor platform running
  under an Ohio State name: the Knowledge Bank repository is DSpace hosted by Atmire, library discovery is Ex Libris Primo, and the LMS is Instructure Canvas. Those tenancies are recorded here as relationships, not as Ohio State contracts.'
examples:
- key_count: 3
  name: Ohio State University Campus Events Example
  slug: ohio-state-university-campus-events-example
- key_count: 3
  name: Ohio State University Chrr Ckan Package List Example
  slug: ohio-state-university-chrr-ckan-package-list-example
- key_count: 3
  name: Ohio State University Chrr Ckan Status Example
  slug: ohio-state-university-chrr-ckan-status-example
- key_count: 3
  name: Ohio State University Classes Search Example
  slug: ohio-state-university-classes-search-example
- key_count: 3
  name: Ohio State University Classes Searchable Terms Example
  slug: ohio-state-university-classes-searchable-terms-example
- key_count: 3
  name: Ohio State University Datacite Provider Example
  slug: ohio-state-university-datacite-provider-example
finops:
- has_sources: true
  method: generated
  name: Ohio State University Finops
  primary_unit: ''
  service_category: Education
  slug: ohio-state-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ohio-state-university.png
jsonld:
- class_count: 16
  name: Ohio State University Context
  property_count: 8
  slug: ohio-state-university-context
layout: provider
modified: '2026-09-01'
name: Ohio State University
nav: Providers
network: true
overview: 'Ohio State University publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Classes API, Events API, and 10 more. Tagged areas include University, Higher Education, Education, United States, and Public Research University.


  The Ohio State University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ohio State University''s developer surface includes engineering blog, authentication, and 19 more developer resources.'
plans:
- name: Ohio State University Plans Pricing
  plan_count: 2
  slug: ohio-state-university-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Ohio State University Rate Limits
  slug: ohio-state-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Ohio State University API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: ohio-state-university-rules
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 23.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.86
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 24.6
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ohio-state-university/ohio-state-university-2026-06-20T190643.png
security:
- kind: authentication
  name: Ohio State University Authentication
  slug: ohio-state-university-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ohio State University Domain Security
  slug: ohio-state-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohio-state-university
tags:
- University
- Higher Education
- Education
- United States
- Public Research University
- Course Catalog
- Open Data
- Research Data
- Institutional Repository
- Library
- Identity Federation
- Open Access
website: https://www.osu.edu/
---
