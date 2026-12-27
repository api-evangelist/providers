---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The University of Tokyo operates three SAML 2.0 entities registered in GakuNin, Japan's academic access federation — two Shibboleth Identity Providers (the central UTokyo IdP at gidp.adm.u-tokyo.ac.jp
  name: UTokyo Identity Federation (GakuNin SAML 2.0)
  slug: gakunin-identity-federation
- baseURL: https://da.dl.itc.u-tokyo.ac.jp/portal
  baseurl_source: declared
  description: IIIF Presentation and Image API endpoints.
  name: University of Tokyo Iiif API
  slug: university-of-tokyo-iiif-api
- baseURL: https://da.dl.itc.u-tokyo.ac.jp/portal
  baseurl_source: declared
  description: Item representations in JSON-LD, CSV and refer/BibIX.
  name: University of Tokyo Items API
  slug: university-of-tokyo-items-api
- baseURL: https://repository.dl.itc.u-tokyo.ac.jp/oai
  baseurl_source: contract
  description: Open Archives Initiative Protocol for Metadata Harvesting, version 2.0.
  name: University of Tokyo Oai Pmh API
  slug: university-of-tokyo-oai-pmh-api
- baseURL: https://repository.dl.itc.u-tokyo.ac.jp/api
  baseurl_source: contract
  description: Deposited items — theses, journal articles, departmental bulletins, research data.
  name: University of Tokyo Records API
  slug: university-of-tokyo-records-api
- baseURL: https://da.dl.itc.u-tokyo.ac.jp/portal
  baseurl_source: declared
  description: OpenSearch-described search over the portal.
  name: University of Tokyo Search API
  slug: university-of-tokyo-search-api
artifact_total: 20
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/utda/mirador/issues
- group: company
  title: ''
  type: Website
  url: https://www.u-tokyo.ac.jp/en/
- group: docs
  title: ''
  type: Documentation
  url: https://da.dl.itc.u-tokyo.ac.jp/portal/en/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://da.dl.itc.u-tokyo.ac.jp/portal/help/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.u-tokyo.ac.jp/en/general/site_policy.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.u-tokyo.ac.jp/en/general/privacy_policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.u-tokyo.ac.jp/en/general/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.u-tokyo.ac.jp/focus/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utda
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/utda/dataset
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-tokyo/
- group: commercial
  title: Reuse conditions of the General Library, The University of Tokyo
  type: License
  url: https://www.lib.u-tokyo.ac.jp/ja/library/general/reuse
- group: other
  title: ''
  type: ResearchRepository
  url: https://repository.dl.itc.u-tokyo.ac.jp/
- group: other
  title: ''
  type: OpenData
  url: https://da.dl.itc.u-tokyo.ac.jp/portal/en/database/list
- group: build
  title: ''
  type: LibraryCatalog
  url: https://opac.dl.itc.u-tokyo.ac.jp/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://catalog.he.u-tokyo.ac.jp/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.gakunin.nii.ac.jp/gakunin-metadata.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.cc.u-tokyo.ac.jp/en/supercomputer/
- group: other
  title: ''
  type: AIPolicy
  url: https://utelecon.adm.u-tokyo.ac.jp/en/docs/ai-tools-in-classes/
- group: build
  title: ''
  type: AITooling
  url: https://utelecon.adm.u-tokyo.ac.jp/notice/2024/0327-ai-service/
- group: docs
  href: https://artifacts.apis.io/university-of-tokyo/openapi/_original/university-of-tokyo-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-tokyo-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-tokyo/json-schema/university-of-tokyo-repository-record.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-tokyo-repository-record.schema.json
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/json-ld/university-of-tokyo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-tokyo-context.jsonld
- group: build
  href: https://artifacts.apis.io/university-of-tokyo/examples/university-of-tokyo-repository-records-list.json
  title: ''
  type: Examples
  url: examples/university-of-tokyo-repository-records-list.json
- group: auth
  href: https://artifacts.apis.io/university-of-tokyo/authentication/university-of-tokyo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-tokyo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-tokyo/scopes/university-of-tokyo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/university-of-tokyo-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/conformance/university-of-tokyo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-tokyo-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/errors/university-of-tokyo-error-handling.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-tokyo-error-handling.yml
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/lifecycle/university-of-tokyo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-tokyo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/vocabulary/university-of-tokyo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-tokyo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-tokyo/rules/university-of-tokyo-harvest-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-tokyo-harvest-rules.yml
- group: auth
  href: https://artifacts.apis.io/university-of-tokyo/security/university-of-tokyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-tokyo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-tokyo/plans/university-of-tokyo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-tokyo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-tokyo/rate-limits/university-of-tokyo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-tokyo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-tokyo/finops/university-of-tokyo-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-tokyo-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-tokyo/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-tokyo/terms/university-of-tokyo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-tokyo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-tokyo/privacy/university-of-tokyo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-tokyo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-tokyo/eligibility/university-of-tokyo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-tokyo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-tokyo/data-license/university-of-tokyo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-tokyo-data-license.yml
created: '2026-06-03'
description: 'The University of Tokyo (東京大学, UTokyo) is Japan''s oldest and largest national research university, founded in 1877, and ranks 28th in the QS World University Rankings. Like almost every institution in this cohort it operates no developer program: there is no API key, no OAuth server, no course or student-information API, no status page, and no OpenAPI, AsyncAPI or GraphQL schema on any host it owns. What it does operate — entirely on its own domain, with no vendor tenancy anywhere in the picture — is library and digital-humanities infrastructure, and that infrastructure is real and standards-conformant rather than nominal. Two OAI-PMH 2.0 endpoints answer live: the UTokyo Repository (self-hosted WEKO3, 69,549 records, seven metadata formats including JPCOAR 2.0 and DDI Codebook) and the Academic Assets Archives Portal (1,957 sets, thirteen years of persistent-deletion metadata). The Archives Portal also serves IIIF Presentation 2.1 manifests, a IIIF Image API 2.0 level2 service
  on iiif.dl.itc.u-tokyo.ac.jp, and DC-NDL item metadata as JSON-LD, CSV and refer/BibIX. The repository additionally exposes an undocumented but fully live JSON records interface. Beyond the library, the university operates three Shibboleth SAML 2.0 entities registered in GakuNin, Japan''s academic access federation — the identity layer is the largest piece of machine-readable engineering the institution actually owns, and it is the piece that never appears in an API catalog. Two honest caveats define this profile: the only API documentation the university publishes exists in Japanese only, so an English-language survey finds nothing here at all; and the documented search API returns HTTP 403 to every external automated client, so it is blocked rather than absent.'
examples:
- key_count: 20
  name: University of Tokyo Archives Item Jsonld
  slug: university-of-tokyo-archives-item-jsonld
- key_count: 8
  name: University of Tokyo Iiif Image Info
  slug: university-of-tokyo-iiif-image-info
- key_count: 14
  name: University of Tokyo Iiif Presentation Manifest
  slug: university-of-tokyo-iiif-presentation-manifest
- key_count: 5
  name: University of Tokyo Repository Record
  slug: university-of-tokyo-repository-record
- key_count: 3
  name: University of Tokyo Repository Records List
  slug: university-of-tokyo-repository-records-list
finops:
- has_sources: true
  method: derived
  name: University of Tokyo Finops
  primary_unit: ''
  service_category: ''
  slug: university-of-tokyo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-tokyo.png
json_schemas:
- name: UTokyo Repository Record
  property_count: 5
  slug: university-of-tokyo-repository-record.schema
- name: UTokyo Repository Records List
  property_count: 3
  slug: university-of-tokyo-repository-records-list.schema
jsonld:
- class_count: 27
  name: University Of Tokyo Context
  property_count: 1
  slug: university-of-tokyo-context
layout: provider
modified: '2026-08-19'
name: University of Tokyo
nav: Providers
network: true
overview: 'University of Tokyo publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Iiif API, Items API, Oai Pmh API, and 3 more. Tagged areas include University, Higher Education, Education, Japan, and Public Research University.


  The University of Tokyo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Tokyo''s developer surface includes documentation, API reference, support, engineering blog, code examples, authentication, and 34 more developer resources.'
plans:
- name: University of Tokyo Plans Pricing
  plan_count: 2
  slug: university-of-tokyo-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: University of Tokyo Rate Limits
  slug: university-of-tokyo-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of Tokyo — harvest rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-tokyo-harvest-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 18.4
      score: 37.0
      weight: 0.15
    base: 46.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.86
  coverage:
    artifact_dirs: 30
    catalog_earned: 70.8
    catalog_earned_first_party: 20.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-tokyo/university-of-tokyo-2026-06-20T200308.png
security:
- kind: authentication
  name: University of Tokyo Authentication
  slug: university-of-tokyo-authentication
  summary_line: none/saml2 · 2 schemes
- kind: domain-security
  name: University of Tokyo Domain Security
  slug: university-of-tokyo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: university-of-tokyo
tags:
- University
- Higher Education
- Education
- Japan
- Public Research University
- Research Data
- Research Repository
- Library
- Digital Archives
- Identity Federation
- IIIF
- OAI-PMH
- Open Access
- Metadata
website: https://www.u-tokyo.ac.jp/en/
---
