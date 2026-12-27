---
access_model:
  confidence: high
  label: Free · unauthenticated public read, no registration offered
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Humboldt-Universität zu Berlin Agentic Access
  operation_count: 31
  slug: humboldt-universitat-zu-berlin-agentic-access
  summary_line: 31 operations
api_count: 1
apis:
- baseURL: https://edoc.hu-berlin.de/server/api
  baseurl_source: declared
  conformant_ops: 2
  description: Public, unauthenticated read API of the edoc-Server, the Open Access institutional repository of Humboldt-Universität zu Berlin, operated by the University Library's Arbeitsgruppe Elektronisches Publi
  name: edoc-Server DSpace REST API
  slug: edoc-rest
- baseURL: https://edoc.hu-berlin.de/server/oai/request
  baseurl_source: declared
  description: OAI-PMH 2.0 metadata harvesting endpoint for the edoc institutional repository, on HU's own host. ?verb=Identify returned 200 on 2026-09-01 with repositoryName "edoc-Server", repositoryIdentifier edoc
  name: edoc-Server OAI-PMH 2.0 Interface
  slug: edoc-oai
- description: Humboldt-Universität zu Berlin operates its own Shibboleth/SAML identity provider, entityID https://shib-idp.cms.hu-berlin.de/idp/shibboleth, registered by DFN-AAI (registrationAuthority https://www.a
  name: HU-IAM Shibboleth Identity Provider (SAML 2.0)
  slug: shibboleth-idp
- description: 'Humboldt-Universität zu Berlin is a DataCite member — provider symbol VLEF, memberType consortium_organization, country DE, ROR https://ror.org/01hcx6992, created 2020-12-11 — with its own DOI prefix '
  name: DataCite Membership (VLEF)
  slug: datacite-membership
- description: HU's Computer- und Medienservice operates its own GitLab instance at scm.cms.hu-berlin.de, hosting institutional projects including the LAUDATIO repository source. GitLab exposes a REST API at /api/v4
  name: HU Berlin GitLab (scm.cms.hu-berlin.de)
  slug: hu-gitlab
- description: Primus, the University Library's central search portal, is an Ex Libris Primo deployment backed by Alma, served from hu-berlin.primo.exlibrisgroup.com under view 49KOBV_HUB:HUB_UB within the KOBV netw
  name: University Library Primus Discovery (Ex Libris Primo/Alma tenancy)
  slug: primo-discovery
- description: The NOMAD Repository for computational materials-science data is registered under HU Berlin's DataCite membership as repository tib.hu ("HU Berlin - NOMAD Repository"), and the NOMAD Laboratory / FAIR
  name: NOMAD Repository (FAIRmat) — HU DOI tenancy
  slug: nomad-repository
- description: GenderOpen is the shared open-access repository for gender studies run jointly by the Freie Universität Berlin, Humboldt-Universität zu Berlin and Technische Universität Berlin. It is a DSpace deploym
  name: GenderOpen Repositorium — HU DOI tenancy
  slug: genderopen
- baseURL: https://www.laudatio-repository.org
  baseurl_source: contract
  conformant_ops: 1
  description: Annotation layers and their preparation metadata
  name: Humboldt-Universität zu Berlin Annotations API
  slug: humboldt-universitat-zu-berlin-annotations-api
- baseURL: https://www.laudatio-repository.org
  baseurl_source: contract
  conformant_ops: 1
  description: Published historical corpora and their header metadata
  name: Humboldt-Universität zu Berlin Corpora API
  slug: humboldt-universitat-zu-berlin-corpora-api
- baseURL: https://www.laudatio-repository.org
  baseurl_source: contract
  conformant_ops: 1
  description: Documents belonging to a published corpus
  name: Humboldt-Universität zu Berlin Documents API
  slug: humboldt-universitat-zu-berlin-documents-api
artifact_total: 34
collections:
- collection_type: open
  name: edoc-Server DSpace REST API (Humboldt-Universität zu Berlin) Core API
  slug: open-humboldt-universitat-zu-berlin-core-api
- collection_type: open
  name: edoc-Server DSpace REST API (Humboldt-Universität zu Berlin) Core Discovery API
  slug: open-humboldt-universitat-zu-berlin-discovery-api
- collection_type: open
  name: edoc-Server DSpace REST API (Humboldt-Universität zu Berlin) Core Root API
  slug: open-humboldt-universitat-zu-berlin-root-api
common:
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/rules/humboldt-universitat-zu-berlin-rules.yml
  title: ''
  type: Spectral
  url: rules/humboldt-universitat-zu-berlin-rules.yml
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/rules/humboldt-universitat-zu-berlin-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/humboldt-universitat-zu-berlin-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/json-ld/humboldt-universitat-zu-berlin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/humboldt-universitat-zu-berlin-context.jsonld
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/vocabulary/humboldt-universitat-zu-berlin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/humboldt-universitat-zu-berlin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/data-model/humboldt-universitat-zu-berlin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/humboldt-universitat-zu-berlin-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://informationssicherheit.hu-berlin.de/de/schwachstellenmeldung
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/errors/humboldt-universitat-zu-berlin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/humboldt-universitat-zu-berlin-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humboldt-universitat-zu-berlin-www-security.txt
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-shib-idp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humboldt-universitat-zu-berlin-shib-idp-security.txt
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-scm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humboldt-universitat-zu-berlin-scm-security.txt
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-edoc-info-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humboldt-universitat-zu-berlin-edoc-info-security.txt
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-agnes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/humboldt-universitat-zu-berlin-agnes-security.txt
- group: agent
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/well-known/humboldt-universitat-zu-berlin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humboldt-universitat-zu-berlin-well-known.yml
- group: other
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/hosts/humboldt-universitat-zu-berlin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/humboldt-universitat-zu-berlin-hosts.yml
- group: build
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/integrations/humboldt-universitat-zu-berlin-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/humboldt-universitat-zu-berlin-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hu-berlin.de/
- group: company
  title: ''
  type: Website
  url: https://www.hu-berlin.de/en
- group: other
  title: ''
  type: ResearchRepository
  url: https://edoc.hu-berlin.de/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.laudatio-repository.org/
- group: other
  title: ''
  type: ResearchRepository
  url: https://media.hu-berlin.de/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://hu-berlin.primo.exlibrisgroup.com/discovery/search?vid=49KOBV_HUB:HUB_UB
- group: learn
  title: ''
  type: CourseCatalog
  url: https://agnes.hu-berlin.de/
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.cms.hu-berlin.de/de/dl/hu-iam/shibboleth
- group: build
  title: ''
  type: AITooling
  url: https://ai-skills.hu-berlin.de/
- group: docs
  title: ''
  type: APIReference
  url: https://www.laudatio-repository.org/docs/elasticapi
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UB-HU-Berlin
- group: other
  title: ''
  type: VCS
  url: https://scm.cms.hu-berlin.de/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/humboldt-universitat-zu-berlin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hu-berlin.de/de/hu/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hu-berlin.de/de/hu/impressum/datenschutzerklaerung
- group: auth
  title: ''
  type: Authentication
  url: https://www.cms.hu-berlin.de/de/dl/hu-iam/shibboleth
- group: design
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/conformance/humboldt-universitat-zu-berlin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/humboldt-universitat-zu-berlin-conformance.yml
- group: other
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/capabilities/humboldt-universitat-zu-berlin-capability-edges.yml
  title: Humboldt-Universität zu Berlin Business Capability Map
  type: X-CapabilityMap
  url: capabilities/humboldt-universitat-zu-berlin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/agentic-access/humboldt-universitat-zu-berlin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humboldt-universitat-zu-berlin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/security/humboldt-universitat-zu-berlin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humboldt-universitat-zu-berlin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/security/humboldt-universitat-zu-berlin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humboldt-universitat-zu-berlin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/plans/humboldt-universitat-zu-berlin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humboldt-universitat-zu-berlin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/rate-limits/humboldt-universitat-zu-berlin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humboldt-universitat-zu-berlin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/finops/humboldt-universitat-zu-berlin-finops.yml
  title: ''
  type: FinOps
  url: finops/humboldt-universitat-zu-berlin-finops.yml
- group: other
  href: https://artifacts.apis.io/humboldt-universitat-zu-berlin/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Humboldt-Universität zu Berlin (HU Berlin) is a public research university in Berlin, Germany, founded in 1810 and ranked #126 in the QS World University Rankings 2025. Like almost every university, HU is a federation of buyers rather than an API producer: it publishes no developer portal, no API terms, no SDKs and not one OpenAPI of its own, and every OpenAPI in this repository was authored by API Evangelist from live probes and says so in its own info.description. What HU does genuinely operate is scholarly and identity infrastructure on its own hosts. The edoc-Server institutional repository at edoc.hu-berlin.de (DSpace 8, self-hosted by the University Library) exposes an unauthenticated read REST API and a full OAI-PMH 2.0 interface advertising eighteen metadata formats including oai_datacite. The LAUDATIO-Repository for historical linguistic corpora, run by the Corpus Linguistics department with the Computer- und Medienservice, publishes a documented, versioned, public
  REST API over its Elasticsearch index. HU operates its own Shibboleth/SAML identity provider, registered in DFN-AAI and published to eduGAIN, and is a DataCite member (VLEF) minting 32,950 DOIs under its own prefix 10.18452 across ten registered repositories. Its library discovery is an Ex Libris Primo/Alma tenancy and is not HU engineering. Note for machine consumers: hu-berlin.de web hosts, including the GitLab instance at scm.cms.hu-berlin.de, sit behind an Anubis proof-of-work bot wall that returns HTTP 200 with a JavaScript challenge instead of content — the data hosts (edoc, LAUDATIO) do not.'
examples:
- key_count: 8
  name: Humboldt-Universität zu Berlin Get Collection Example
  slug: humboldt-universitat-zu-berlin-get-collection-example
- key_count: 2
  name: Humboldt-Universität zu Berlin List Communities Example
  slug: humboldt-universitat-zu-berlin-list-communities-example
- key_count: 1
  name: Humboldt-Universität zu Berlin Search Objects Example
  slug: humboldt-universitat-zu-berlin-search-objects-example
finops:
- has_sources: true
  method: generated
  name: Humboldt-Universität zu Berlin Finops
  primary_unit: ''
  service_category: Education
  slug: humboldt-universitat-zu-berlin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/humboldt-universitat-zu-berlin.png
json_schemas:
- name: DSpace Collection
  property_count: 8
  slug: humboldt-universitat-zu-berlin-collection
- name: DSpace Community
  property_count: 8
  slug: humboldt-universitat-zu-berlin-community
- name: CountEnvelope
  property_count: 5
  slug: humboldt-universitat-zu-berlin-count-envelope
- name: HitListEnvelope
  property_count: 4
  slug: humboldt-universitat-zu-berlin-hit-list-envelope
- name: DSpace Item
  property_count: 12
  slug: humboldt-universitat-zu-berlin-item
- name: PagedResponse
  property_count: 3
  slug: humboldt-universitat-zu-berlin-paged-response
json_structures:
- name: Humboldt-Universität zu Berlin Community Structure
  property_count: 7
  slug: humboldt-universitat-zu-berlin-community-structure
- name: Humboldt-Universität zu Berlin Item Structure
  property_count: 11
  slug: humboldt-universitat-zu-berlin-item-structure
jsonld:
- class_count: 15
  name: Humboldt Universitat Zu Berlin Context
  property_count: 8
  slug: humboldt-universitat-zu-berlin-context
layout: provider
modified: '2026-09-01'
name: Humboldt-Universität zu Berlin
nav: Providers
network: true
overview: 'Humboldt-Universität zu Berlin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including edoc-Server DSpace REST API, edoc-Server OAI-PMH 2.0 Interface, Annotations API, and 8 more. Tagged areas include University, Higher Education, Education, Research, and Germany.


  The Humboldt-Universität zu Berlin catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Humboldt-Universität zu Berlin''s developer surface includes documentation, API reference, authentication, and 37 more developer resources.'
plans:
- name: Humboldt-Universität zu Berlin Plans Pricing
  plan_count: 2
  slug: humboldt-universitat-zu-berlin-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Humboldt-Universität zu Berlin Rate Limits
  slug: humboldt-universitat-zu-berlin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Humboldt-Universität zu Berlin — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 3
    warn: 3
  slug: humboldt-universitat-zu-berlin-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Humboldt-Universität zu Berlin API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 3
  slug: humboldt-universitat-zu-berlin-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 26.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.97
  coverage:
    artifact_dirs: 29
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.0
  facets:
    access_clarity: 4.3
    contract_governance: 41.7
    contract_quality: 38.3
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 66.7
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/humboldt-universitat-zu-berlin/humboldt-universitat-zu-berlin-2026-06-20T182937.png
security:
- kind: domain-security
  name: Humboldt-Universität zu Berlin Domain Security
  slug: humboldt-universitat-zu-berlin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Humboldt-Universität zu Berlin Vulnerability Disclosure
  slug: humboldt-universitat-zu-berlin-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: humboldt-universitat-zu-berlin
tags:
- University
- Higher Education
- Education
- Research
- Germany
- Berlin
- Institutional Repository
- Research Data
- Open Access
- Library
- Identity Federation
- OAI-PMH
- DataCite
- Shibboleth
- Corpus Linguistics
website: https://www.hu-berlin.de/en
---
