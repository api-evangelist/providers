---
access_model:
  confidence: high
  label: Free · affiliation-gated
  onboarding: unknown
  pricing: free
  public: true
  source:
  - authentication
  - probed
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 0
  name: University of Geneva Agentic Access
  operation_count: 337
  slug: university-of-geneva-agentic-access
  summary_line: 337 operations · 148 acting
api_count: 1
apis:
- description: The University of Geneva's own SAML 2.0 Shibboleth Identity Provider, published as machine-readable metadata in SWITCHaai, the Swiss national research and education identity federation. entityID https
  name: UNIGE Shibboleth Identity Provider (SWITCHaai)
  slug: switchaai-idp
- description: OAI-PMH 2.0 metadata-harvesting interface for the Archive ouverte UNIGE institutional repository, exposing the University's scientific publications in Dublin Core and two UNIGE-specific schemas. Anony
  name: Archive ouverte UNIGE OAI-PMH
  slug: archive-ouverte-oai
- baseURL: https://access.yareta.unige.ch
  baseurl_source: declared
  conformant_ops: 0
  description: 'The access/accession module of Yareta, the University of Geneva e-Research long-term research-data preservation platform: discover, order and download archives (AIP/DIP). Runs on UNIGE''s own host acce'
  name: Yareta Access API
  slug: university-of-geneva-access-api
- baseURL: https://ingest.yareta.unige.ch
  baseurl_source: declared
  description: 'The pre-ingest/ingest module of Yareta: deposit, validate and submit research data, reserve a DOI, and submit a SIP for archiving. Runs on UNIGE''s own host ingest.yareta.unige.ch. Fully bearer-gated —'
  name: Yareta Ingest API
  slug: university-of-geneva-ingest-api
- baseURL: https://access.yareta.unige.ch
  baseurl_source: declared
  description: The OAI-PMH provider-information surface of the Yareta access module — sets, metadata formats and provider configuration for harvesting UNIGE research-data descriptions. Distinct from the Archive ouve
  name: Yareta OAI-PMH Provider API
  slug: university-of-geneva-oai-pmh-api
- description: A self-hosted GitLab instance operated by the University on its own domain, serving an anonymous GitLab REST API v4 over its public projects. GET /api/v4/projects returned 200 with X-Total 1146 on 202
  name: UNIGE GitLab REST API
  slug: gitlab
- description: A UNIGE-developed prediction service for protein N-terminal modifications (initial methionine cleavage and N-terminal acetylation) across taxonomic groups. Accepts protein sequences by HTTP POST in FA
  name: Terminus Protein Prediction API
  slug: terminus
- description: The University of Geneva's library discovery and management tenancy. Its catalog runs on Ex Libris Primo and Alma operated by SLSP (Swiss Library Service Platform), the national academic library conso
  name: swisscovery UNIGE (SLSP / Ex Libris)
  slug: swisscovery-slsp
- description: 'UNIGE is a registered DataCite repository operator through the Swiss consortium (DataCite provider "opkb"). Two repository accounts and two DOI prefixes are delegated to it: ethz.genfyareta ("Uni Genf'
  name: DataCite Repository Membership
  slug: datacite-membership
- description: The University of Geneva is a Crossref member, id 13327, primary-name "Universite de Geneve". Recorded as a registry relationship. Crossref's API is Crossref's and is not saved here. Verified live 202
  name: Crossref Membership
  slug: crossref-membership
- description: 'ROR identifier https://ror.org/01swzsf04 for the University of Geneva. Notable because the institution''s own live service declares it: the public Yareta configuration endpoint reports dlcm.repository.'
  name: ROR Organization Identifier
  slug: ror-registration
artifact_total: 34
collections:
- collection_type: open
  name: Yareta Research Data Access API
  slug: open-university-of-geneva-access-api
- collection_type: open
  name: Yareta Research Data Access Ingest API
  slug: open-university-of-geneva-ingest-api
- collection_type: open
  name: Yareta Research Data Access OAI-PMH API
  slug: open-university-of-geneva-oai-pmh-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.unige.ch/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.unige.ch/eresearch/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.unige.ch/eresearch/en/services/yareta/
- group: other
  title: ''
  type: ResearchRepository
  url: https://archive-ouverte.unige.ch/
- group: other
  title: ''
  type: ResearchRepository
  url: https://yareta.unige.ch/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://unige.swisscovery.slsp.ch/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://pgc.unige.ch/
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.aai.switch.ch/metadata.switchaai.xml
- group: build
  title: ''
  type: AITooling
  url: https://www.unige.ch/ia/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dis-unige
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.unige.ch/
- group: operate
  title: ''
  type: Support
  url: https://www.unige.ch/help
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-geneva/
- group: company
  title: ''
  type: Blog
  url: https://www.unige.ch/feed/rss
- group: auth
  href: https://artifacts.apis.io/university-of-geneva/authentication/university-of-geneva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-geneva-authentication.yml
- group: design
  href: https://artifacts.apis.io/university-of-geneva/conformance/university-of-geneva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-geneva-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-geneva/errors/university-of-geneva-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-geneva-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-geneva/lifecycle/university-of-geneva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-geneva-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-geneva/rules/university-of-geneva-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/university-of-geneva-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/university-of-geneva/agentic-access/university-of-geneva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-geneva-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-geneva/security/university-of-geneva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-geneva-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-geneva/plans/university-of-geneva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-geneva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-geneva/rate-limits/university-of-geneva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-geneva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-geneva/finops/university-of-geneva-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-geneva-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-geneva/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Geneva (Université de Genève, UNIGE) is a public research university in Geneva, Switzerland, founded in 1559 and ranked #93 in the QS World University Rankings 2025. Like almost every university it is a federation of buyers rather than an API producer, and it operates no central developer portal, no API gateway, no public key issuance and no self-service onboarding of any kind. What it does operate is unusually real for this cohort, and all of it sits under unige.ch: the Archive ouverte UNIGE institutional repository runs on the University''s OWN software (the Identify response reports "AoU v2.3.5", not DSpace, EPrints or Figshare) and serves a live OAI-PMH 2.0 endpoint anonymously; Yareta, the e-Research long-term research-data preservation platform built on the Swiss DLCM/Solidify stack that UNIGE itself leads, exposes access and ingest REST modules on its own hosts with one genuinely public configuration endpoint and everything else behind a bearer token;
  a self-hosted GitLab serves an anonymous REST API over 1,146 public projects; and the Terminus protein-prediction service offers a small anonymous research API. UNIGE''s strongest machine-readable surface is one universities are rarely credited for: its own Shibboleth SAML 2.0 Identity Provider, registered in the SWITCHaai national federation alongside 122 other unige.ch entities. Its library is a tenancy, not an asset — Ex Libris Alma/Primo operated by the SLSP consortium — and its DOI, publication and organization identifiers are registry memberships at DataCite, Crossref and ROR. There is no open-data portal, no course-catalog API (pgc.unige.ch soft-404s every /api path back to its own HTML) and no teaching-and-learning interoperability surface.'
examples:
- key_count: 7
  name: University of Geneva Aip Response Example
  slug: university-of-geneva-aip-response-example
- key_count: 5
  name: University of Geneva Order Create Request Example
  slug: university-of-geneva-order-create-request-example
- key_count: 8
  name: University of Geneva Order Response Example
  slug: university-of-geneva-order-response-example
- key_count: 5
  name: University of Geneva Orgunit Response Example
  slug: university-of-geneva-orgunit-response-example
finops:
- has_sources: true
  method: generated
  name: University of Geneva Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-geneva-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-geneva.png
json_schemas:
- name: Yareta Archival Information Package (AIP)
  property_count: 33
  slug: university-of-geneva-aip
- name: Yareta Dissemination Information Package (DIP)
  property_count: 8
  slug: university-of-geneva-dip
- name: Yareta Order
  property_count: 19
  slug: university-of-geneva-order
- name: Yareta Organizational Unit
  property_count: 10
  slug: university-of-geneva-orgunit
json_structures:
- name: University of Geneva Aip Structure
  property_count: 33
  slug: university-of-geneva-aip-structure
- name: University of Geneva Order Structure
  property_count: 19
  slug: university-of-geneva-order-structure
- name: University of Geneva Orgunit Structure
  property_count: 10
  slug: university-of-geneva-orgunit-structure
jsonld:
- class_count: 30
  name: University Of Geneva Context
  property_count: 5
  slug: university-of-geneva-context
layout: provider
modified: '2026-09-01'
name: University of Geneva
nav: Providers
network: true
overview: 'University of Geneva publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Yareta Access API, Yareta Ingest API, Yareta OAI-PMH Provider API, and 8 more. Tagged areas include Education, Higher Education, University, Public Research University, and Open Science.


  The University of Geneva catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of Geneva''s developer surface includes documentation, GitHub presence, support, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: University of Geneva Plans Pricing
  plan_count: 2
  slug: university-of-geneva-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: University of Geneva Rate Limits
  slug: university-of-geneva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: University of Geneva — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: university-of-geneva-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: University of Geneva API Rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 4
  slug: university-of-geneva-rules
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 18.4
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 34.5
    developer_ergonomics: 22.1
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 22.2
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-geneva/university-of-geneva-2026-06-20T200151.png
security:
- kind: authentication
  name: University of Geneva Authentication
  slug: university-of-geneva-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Geneva Domain Security
  slug: university-of-geneva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: university-of-geneva
tags:
- Education
- Higher Education
- University
- Public Research University
- Open Science
- Research Data
- Institutional Repository
- Research Repository
- Identity Federation
- OAI-PMH
- Switzerland
- Europe
website: https://www.unige.ch/
---
