---
access_model:
  confidence: high
  label: Free · no onboarding path · REST surfaces closed to the public
  onboarding: unknown
  pricing: free
  public: false
  source:
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 1
  name: University of Bern Agentic Access
  operation_count: 46
  slug: university-of-bern-agentic-access
  summary_line: 46 operations · 16 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: OAI-PMH 2.0 metadata-harvesting endpoint for BORIS Portal, the University of Bern's institutional repository and current research information system. Runs on a Bern-operated host under the university'
  name: BORIS Portal OAI-PMH Endpoint
  slug: boris-oai
- description: BORIS Portal runs DSpace with the DSpace-CRIS extension and, by design, exposes a HAL/JSON REST API at /server/api covering communities, collections, items, bitstreams and CRIS research entities. It i
  name: BORIS Portal DSpace REST API (public access suspended)
  slug: boris-rest
- description: 'OAI-PMH 2.0 endpoint for Bern Open Publishing, the University Library''s diamond open-access journal platform, self-hosted on bop.unibe.ch on Open Journal Systems 3.4.0.6. Verified live 2026-09-01: rep'
  name: Bern Open Publishing (BOP Serials) OAI-PMH Endpoint
  slug: bop-oai
- description: 'The Open Journal Systems REST API v1 on the University Library''s Bern Open Publishing platform. Present and responding, but closed: an anonymous GET of /index.php/index/api/v1/contexts returns HTTP 40'
  name: Bern Open Publishing OJS REST API (token required)
  slug: bop-rest
- description: The University Library of Bern runs an Upptime uptime monitor over the 15 public applications it operates, publishing a live status site plus per-service JSON endpoints (uptime.json, response-time.jso
  name: University Library Public Services Status API
  slug: ub-services-status
- description: A IIIF server operated by the University Library of Bern at iiif.ub.unibe.ch, serving images for its digitized collections (Collection Ryhiner, DigiBern, Berner Ortsgeschichten and others) and monitor
  name: University Library IIIF Image Server
  slug: ub-iiif
- description: The University of Bern operates its own SAML 2.0 / Shibboleth Identity Provider, published as machine-readable metadata in the SWITCHaai federation aggregate (the Swiss national research-and-education
  name: SWITCHaai Identity Federation — University of Bern IdP
  slug: switchaai-idp
- description: 'The University of Bern is a DataCite direct member, registering DOIs for its research outputs. Verified 2026-09-01 at https://api.datacite.org/providers/unibe (200): symbol UNIBE, memberType direct_me'
  name: DataCite Membership — University of Bern (UNIBE)
  slug: datacite-member
- description: The University of Bern's Research Organization Registry identifier, https://ror.org/02k7v4d05, verified live 2026-09-01. Domain unibe.ch, established 1834, located in Bern, Switzerland; cross-referenc
  name: ROR Registry Record — University of Bern
  slug: ror-record
- description: Library discovery for the University of Bern runs on swisscovery, the Swiss Library Service Platform's shared Ex Libris Alma / Primo VE installation. Bern has an institution-specific tenant view at ht
  name: swisscovery — University Library of Bern tenant view
  slug: swisscovery-tenant
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Activities
  name: University of Bern Activities API
  slug: university-of-bern-activities-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Client Prefixes
  name: University of Bern Client Prefixes API
  slug: university-of-bern-client-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Clients
  name: University of Bern Clients API
  slug: university-of-bern-clients-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: The credentials API from University of Bern, for credentials.
  name: University of Bern Credentials API
  slug: university-of-bern-credentials-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Doi API from University of Bern, for doi.
  name: University of Bern Doi API
  slug: university-of-bern-doi-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: DOIs
  name: University of Bern Dois API
  slug: university-of-bern-dois-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Events
  name: University of Bern Events API
  slug: university-of-bern-events-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Heartbeat
  name: University of Bern Heartbeat API
  slug: university-of-bern-heartbeat-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Media API from University of Bern, for media.
  name: University of Bern Media API
  slug: university-of-bern-media-api
- baseURL: https://mds.test.datacite.org
  baseurl_source: declared
  description: The Metadata API from University of Bern, for metadata.
  name: University of Bern Metadata API
  slug: university-of-bern-metadata-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Prefixes
  name: University of Bern Prefixes API
  slug: university-of-bern-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Provider Prefixes
  name: University of Bern Provider Prefixes API
  slug: university-of-bern-provider-prefixes-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Providers
  name: University of Bern Providers API
  slug: university-of-bern-providers-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: Reports
  name: University of Bern Reports API
  slug: university-of-bern-reports-api
- baseURL: https://api.test.datacite.org
  baseurl_source: declared
  description: The repositories API from University of Bern, for repositories.
  name: University of Bern Repositories API
  slug: university-of-bern-repositories-api
- baseURL: https://analytics.datacite.org
  baseurl_source: declared
  description: Usage Tracker Metric API
  name: University of Bern Usage Tracker API
  slug: university-of-bern-usage-tracker-api
artifact_total: 57
common:
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-junioracademics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-junioracademics-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-bern/agentic-access/university-of-bern-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-bern-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-bern/rules/university-of-bern-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-bern-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-bern/json-ld/university-of-bern-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-bern-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-bern/vocabulary/university-of-bern-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-bern-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/university-of-bern/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-bern/data-model/university-of-bern-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-bern-data-model.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bern/security/university-of-bern-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/university-of-bern-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/university-of-bern/errors/university-of-bern-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-bern-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-www-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-intern-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-intern-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-initiativeafrique-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-initiativeafrique-security.txt
- group: auth
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-beratungswegweiser-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-bern-beratungswegweiser-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-bern/well-known/university-of-bern-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-bern-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-bern/hosts/university-of-bern-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-bern-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-bern/integrations/university-of-bern-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-bern-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-bern/vendors/university-of-bern-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-bern-vendors.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bern/authentication/university-of-bern-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-bern-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.unibe.ch/index_eng.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.ub.unibe.ch/services/digital_scholarship/apis/index_eng.html
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.ub.unibe.ch/services/open_science/boris_portal/index_eng.html
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ubbern.swisscovery.slsp.ch
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.unibe.ch/studies/student_starter_kit/tools/cts/index_eng.html
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.aai.switch.ch/metadata.switchaai.xml
- group: other
  title: ''
  type: ResearchComputing
  url: https://hpc-unibe-ch.github.io/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.unibe.ch/universitaet/organisation/leitung_und_zentralbereich/vizerektorat_lehre/startseite_vizerektorat_lehre/faq_zur_verwendung_von_ki_gestuetzten_hilfsmitteln_in_der_lehre__vizerektorat_lehre_universitaet_bern/index_ger.html
- group: build
  title: ''
  type: AITooling
  url: https://www.ub.unibe.ch/service/ki_im_wissenschaftlichen_arbeiten/index_ger.html
- group: operate
  title: ''
  type: Status
  url: https://ub-unibe-ch.github.io/ub-public-services-status/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/id-unibe-ch
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ub-unibe-ch
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hpc-unibe-ch
- group: operate
  title: ''
  type: Support
  url: https://www.ub.unibe.ch/about_us/contacts/index_eng.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unibe.ch/legal_notice/index_eng.html
- group: company
  title: ''
  type: Blog
  url: https://www.unibe.ch/news/index_eng.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-bern/
- group: design
  href: https://artifacts.apis.io/university-of-bern/conformance/university-of-bern-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-bern-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bern/security/university-of-bern-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-bern-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-bern/security/university-of-bern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-bern-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bern/plans/university-of-bern-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-bern-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-bern/rate-limits/university-of-bern-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-bern-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bern/finops/university-of-bern-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-bern-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-bern/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bern/terms/university-of-bern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-bern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-bern/eligibility/university-of-bern-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-bern-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-bern/data-license/university-of-bern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-bern-data-license.yml
coverage:
  checked: '2026-09-01'
  detail: 'Bern''s open surfaces are harvesting protocols and registry memberships; every REST surface it operates is closed to anonymous callers. BORIS Portal (boris-portal.unibe.ch) serves a soft-200 "Temporary Access Restriction" HTML page to the entire public — root and /server/api alike — stating that access "is currently granted exclusively to" the University of Bern network, the Inselspital network and university VPN connections, and boristheses.unibe.ch serves the same page. Only /server/oai/request is exempted, and it returns real OAI-PMH XML. The Bern Open Publishing OJS REST API answers api.403.unauthorized without a token. There is no developer portal, no OpenAPI, and no llms.txt anywhere on a unibe.ch host. This is a correct thin profile, not a failed crawl: the surfaces were reached, read, and are genuinely closed.'
  evidence:
  - status: 200
    url: https://boris-portal.unibe.ch/server/oai/request?verb=Identify
  - status: 200
    url: https://boris-portal.unibe.ch/server/api
  - status: 200
    url: https://boris-portal.unibe.ch/
  - status: 200
    url: https://bop.unibe.ch/index.php/index/oai?verb=Identify
  - status: 403
    url: https://bop.unibe.ch/index.php/index/api/v1/contexts
  - status: 404
    url: https://www.unibe.ch/llms.txt
  - status: 500
    url: https://www.unibe.ch/sitemap.xml
  - status: 200
    url: https://www.unibe.ch/.well-known/security.txt
  - status: 0
    url: https://opendata.iwi.unibe.ch/
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'The University of Bern (Universität Bern), founded in 1834, is a comprehensive public research university in the Swiss capital with around 16,000 students across eight faculties. It is a federation of buyers rather than an API producer: it operates no developer portal, publishes no OpenAPI, AsyncAPI, JSON Schema, apis.json, llms.txt or agent card on any host it controls, and offers no self-service API onboarding of any kind. What it does operate is protocol- and identity-shaped. Two OAI-PMH 2.0 harvesting endpoints run on its own hosts — BORIS Portal, the institutional repository and CRIS on DSpace, and BOP Serials, the Bern Open Publishing OJS platform — and both answered verb=Identify live. The University Library publishes an Upptime status page whose per-service JSON is the only genuinely open, machine-readable HTTP API in this profile. The university runs its own Shibboleth Identity Provider inside the SWITCHaai federation (entityID https://aai-idp.unibe.ch/idp/shibboleth,
  scope unibe.ch, 52 service providers), and it is a direct DataCite member (symbol UNIBE) with five registered repositories. Everything transactional is closed: BORIS Portal''s DSpace REST API is not merely authenticated but deliberately suspended for the public — the whole host answers every anonymous request with a "Temporary Access Restriction" page citing automated-traffic volume and allowing only the University of Bern network, the Inselspital network and university VPN — and the OJS REST API returns api.403.unauthorized. Library discovery runs on a vendor platform under a Bern-specific tenant view (swisscovery / Ex Libris Primo VE), and the course system KSL sits behind SWITCH AAI. The library''s much-linked "APIs" page is a curated guide to OTHER organizations'' APIs (OpenAlex, Crossref, Scopus, Elsevier, IEEE), not to anything Bern operates.'
finops:
- has_sources: true
  method: generated
  name: University of Bern Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-bern-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-bern.png
json_schemas:
- name: Activity
  property_count: 3
  slug: university-of-bern-activity
- name: ApiKeyCreated
  property_count: 1
  slug: university-of-bern-api-key-created
- name: ApiKey
  property_count: 4
  slug: university-of-bern-api-key
- name: certificate
  property_count: 0
  slug: university-of-bern-certificate
- name: ClientPrefix
  property_count: 4
  slug: university-of-bern-client-prefix
- name: Client
  property_count: 4
  slug: university-of-bern-client
- name: client-type
  property_count: 0
  slug: university-of-bern-client-type
- name: DoiDetailItem
  property_count: 1
  slug: university-of-bern-doi-detail-item
- name: DoiListItem
  property_count: 4
  slug: university-of-bern-doi-list-item
- name: Event
  property_count: 3
  slug: university-of-bern-event
- name: Links
  property_count: 2
  slug: university-of-bern-links
- name: MetaArray
  property_count: 0
  slug: university-of-bern-meta-array
- name: MetaCore
  property_count: 3
  slug: university-of-bern-meta-core
- name: Prefix
  property_count: 4
  slug: university-of-bern-prefix
- name: ProviderPrefix
  property_count: 4
  slug: university-of-bern-provider-prefix
- name: Provider
  property_count: 4
  slug: university-of-bern-provider
- name: Report
  property_count: 4
  slug: university-of-bern-report
- name: RepositoryResponse
  property_count: 3
  slug: university-of-bern-repository-response
- name: repositoryType
  property_count: 0
  slug: university-of-bern-repository-type
- name: subject
  property_count: 6
  slug: university-of-bern-subject
- name: TotalsObject
  property_count: 5
  slug: university-of-bern-totals-object
jsonld:
- class_count: 13
  name: University Of Bern Context
  property_count: 5
  slug: university-of-bern-context
layout: provider
modified: '2026-09-01'
name: University of Bern
nav: Providers
network: true
overview: 'University of Bern publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Activities API, Client Prefixes API, Clients API, and 23 more. Tagged areas include University, Higher Education, Education, Switzerland, and Public Research University.


  The University of Bern catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Bern''s developer surface includes authentication, documentation, status page, GitHub presence, support, engineering blog, and 40 more developer resources.'
plans:
- name: University of Bern Plans Pricing
  plan_count: 2
  slug: university-of-bern-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: University of Bern Rate Limits
  slug: university-of-bern-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: University of Bern API Rules
  rule_count: 61
  severity_counts:
    error: 44
    hint: 0
    info: 9
    warn: 8
  slug: university-of-bern-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 18.4
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.03
  coverage:
    artifact_dirs: 29
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 75.5
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-bern/university-of-bern-2026-06-20T200135.png
security:
- kind: authentication
  name: University of Bern Authentication
  slug: university-of-bern-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: University of Bern Domain Security
  slug: university-of-bern-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: University of Bern Vulnerability Disclosure
  slug: university-of-bern-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: university-of-bern-create-doi-with-metadata-and-media
  slug: university-of-bern-create-doi-with-metadata-and-media
  url: https://artifacts.apis.io/university-of-bern/skills/university-of-bern-create-doi-with-metadata-and-media.md
slug: university-of-bern
tags:
- University
- Higher Education
- Education
- Switzerland
- Public Research University
- Research
- Open Science
- Open Access
- Institutional Repository
- Library
- OAI-PMH
- Identity Federation
- Shibboleth
- Research Computing
- Scholarly Publishing
website: https://www.unibe.ch/index_eng.html
---
