---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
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
    pagination_ratio: partial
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenSearch 1.1 query interface returning an Atom feed of repository records, served from the institution's own host. Verified live 2026-08-19 (HTTP 200, 32KB Atom response for query=test).
  name: PKU Institutional Repository OpenSearch Feed
  slug: ir-opensearch
- description: The university's federated identity provider, publishing live Shibboleth/SAML 2.0 metadata as machine-readable XML. Declares SAML 2.0 POST, POST-SimpleSign and Redirect SSO/SLO bindings, the legacy Sh
  name: Peking University Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: idp-saml
- description: China's national identity federation for higher education and research, operated by Peking University and a full eduGAIN member. 1,042 SAML entities in eduGAIN carry CARSI as their registration author
  name: CARSI — CERNET Authentication and Resource Sharing Infrastructure
  slug: carsi
- description: OpenSCOW ("Super Computing On Web") is an HPC portal and management system authored at Peking University; CraneSched is its distributed scheduler for HPC and AI workloads. Their APIs are defined in ro
  name: OpenSCOW / CraneSched research-computing APIs
  slug: openscow
- description: Dataverse-based research data repository operated by the PKU Library across social science, health, bioinformatics and NLP collections. Verified live by this catalog on 2026-06-03 (183 dataverses, 485
  name: PKU Open Research Data Platform (Dataverse REST API)
  slug: opendata-rest
- description: OAI-PMH 2.0 metadata-harvesting endpoint for the Open Research Data Platform, verified responding to the Identify verb on 2026-06-03 with Dublin Core and DataCite support via the XOAI toolkit. Unreach
  name: PKU Open Research Data Platform (OAI-PMH)
  slug: opendata-oaipmh
- baseURL: https://ir.pku.edu.cn/rest
  baseurl_source: declared
  description: Collections of items inside a community.
  name: Peking University Collections API
  slug: peking-collections-api
- baseURL: https://ir.pku.edu.cn/rest
  baseurl_source: declared
  description: Top-level organisational units of the repository (schools, departments, patent and thesis collections).
  name: Peking University Communities API
  slug: peking-communities-api
- baseURL: https://ir.pku.edu.cn/oai
  baseurl_source: contract
  description: OAI-PMH 2.0 verbs for harvesting repository metadata.
  name: Peking University Harvesting API
  slug: peking-harvesting-api
- baseURL: https://ir.pku.edu.cn/rest
  baseurl_source: declared
  description: Individual repository records — articles, theses, patents — and their metadata and bitstreams.
  name: Peking University Items API
  slug: peking-items-api
- baseURL: https://ir.pku.edu.cn/rest
  baseurl_source: declared
  description: Service liveness and authentication state.
  name: Peking University Status API
  slug: peking-status-api
artifact_total: 21
common:
- group: commercial
  title: MulanPSL-2.0
  type: License
  url: https://github.com/PKUHPC/OpenSCOW/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/peking/capabilities/peking-capability-edges.yml
  title: Peking University Business Capability Map
  type: CapabilityMap
  url: capabilities/peking-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PKUHPC/OpenSCOW/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PKUHPC/OpenSCOW/releases
- group: company
  title: ''
  type: Website
  url: https://www.pku.edu.cn/
- group: company
  title: ''
  type: About
  url: https://english.pku.edu.cn/
- group: other
  title: ''
  type: ResearchRepository
  url: https://ir.pku.edu.cn/
- group: other
  title: ''
  type: OpenData
  url: https://opendata.pku.edu.cn/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.carsi.edu.cn/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://lib.pku.edu.cn/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://dean.pku.edu.cn/
- group: other
  title: ''
  type: ResearchComputing
  url: https://hpc.pku.edu.cn/
- group: other
  title: ''
  type: AIPolicy
  url: https://stl.pku.edu.cn/uploads/202411/26102211_98533_67921156%5B-%5DSTLAcademicRules-AIPolicy-Fall2024.pdf
- group: build
  title: ''
  type: AITooling
  url: https://lrcguides.stl.pku.edu.cn/c.php?g=967766&p=7037024
- group: company
  title: ''
  type: Blog
  url: https://news.pku.edu.cn/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PKUHPC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/peking-university/
- group: auth
  href: https://artifacts.apis.io/peking/authentication/peking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peking-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peking/scopes/peking-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peking-scopes.yml
- group: design
  href: https://artifacts.apis.io/peking/conformance/peking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/peking-conformance.yml
- group: design
  href: https://artifacts.apis.io/peking/errors/peking-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/peking-errors.yml
- group: design
  href: https://artifacts.apis.io/peking/lifecycle/peking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/peking-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/peking/vocabulary/peking-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/peking-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/peking/json-schema/peking-ir-item.json
  title: ''
  type: JSONSchema
  url: json-schema/peking-ir-item.json
- group: build
  href: https://artifacts.apis.io/peking/examples/peking-ir-oai-identify-response.xml
  title: ''
  type: Examples
  url: examples/peking-ir-oai-identify-response.xml
- group: design
  href: https://artifacts.apis.io/peking/json-ld/peking-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/peking-context.jsonld
- group: auth
  href: https://artifacts.apis.io/peking/security/peking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peking-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/peking/plans/peking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/peking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/peking/rate-limits/peking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/peking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peking/finops/peking-finops.yml
  title: ''
  type: FinOps
  url: finops/peking-finops.yml
- group: other
  href: https://artifacts.apis.io/peking/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/peking/terms/peking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peking-terms-of-service.yml
created: '2026-06-03'
description: Peking University (北京大学, PKU) is a public research university in Beijing and, with Tsinghua, one of the two apex institutions of the Chinese system. Like most universities it operates no central developer portal and publishes no OpenAPI, but unlike most it runs three genuinely institution-operated machine-readable surfaces. Its Institutional Repository at ir.pku.edu.cn — PKU Library, Handle prefix 20.500.11897, content back to 2015 — answers an unauthenticated JSON REST API, a conforming OAI-PMH 2.0 endpoint advertising twelve metadata formats, and an OpenSearch Atom feed. Its Shibboleth identity provider publishes live SAML 2.0 metadata and has been in eduGAIN production since June 2019. Most significantly, the Peking University Computer Center operates CARSI, China's national research-and-education identity federation and a full eduGAIN member, which is the registration authority for 1,042 federated entities and serves 500+ Chinese universities; PKU also runs the national
  eduroam service. The PKU HPC group additionally authors OpenSCOW and CraneSched, open-source HPC platform and scheduler whose APIs are defined in some forty Protocol Buffer files, though those describe self-hosted software rather than a hosted endpoint. The Dataverse-based Open Research Data Platform at opendata.pku.edu.cn was verified live in June 2026 but did not answer any HTTPS request during this pass. No API is documented for developers, none carries a versioning or deprecation policy, and campus systems — IAAA authentication, the 教学网 LMS, the registrar — are gated. The footprint is small, real, and almost entirely a by-product of scholarly infrastructure rather than a developer programme.
finops:
- has_sources: true
  method: generated
  name: Peking University Finops
  primary_unit: ''
  service_category: Education
  slug: peking-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peking.png
json_schemas:
- name: PKU Institutional Repository Collection
  property_count: 18
  slug: peking-ir-collection
- name: PKU Institutional Repository Community
  property_count: 15
  slug: peking-ir-community
- name: PKU Institutional Repository Item
  property_count: 14
  slug: peking-ir-item
jsonld:
- class_count: 17
  name: Peking Context
  property_count: 4
  slug: peking-context
layout: provider
modified: '2026-08-19'
name: Peking University
nav: Providers
network: true
overview: 'Peking University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Collections API, Communities API, Harvesting API, and 8 more. Tagged areas include University, Higher Education, Education, China, and Public Research University.


  The Peking University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Peking University''s developer surface includes engineering blog, authentication, code examples, and 29 more developer resources.'
plans:
- name: Peking University Plans Pricing
  plan_count: 2
  slug: peking-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Peking University Rate Limits
  slug: peking-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Peking University API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: peking-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 18.4
      score: 29.1
      weight: 0.15
    base: 37.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.2
    catalog_earned_first_party: 0.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 71.2
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/peking/peking-2026-06-20T191532.png
security:
- kind: authentication
  name: Peking University Authentication
  slug: peking-authentication
  summary_line: saml2/shibboleth/cas/oauth2/none · 4 schemes
- kind: domain-security
  name: Peking University Domain Security
  slug: peking-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: peking
tags:
- University
- Higher Education
- Education
- China
- Public Research University
- C9 League
- Research Repository
- Identity Federation
- Research Data
- Open Data
- Research Computing
- OAI-PMH
website: https://www.pku.edu.cn/
---
