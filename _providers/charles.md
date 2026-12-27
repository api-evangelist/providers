---
access_model:
  confidence: high
  label: Free · no key required
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  trial: false
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Charles University Agentic Access
  operation_count: 23
  slug: charles-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 5
apis:
- baseURL: https://lindat.mff.cuni.cz/services/translation/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Source and target language operations of the LINDAT Machine Translation API, operated by the Institute of Formal and Applied Linguistics (UFAL) at Charles University. Translation is performed by posti
  name: LINDAT Translation Languages API
  slug: charles-languages-api
- baseURL: https://lindat.mff.cuni.cz/services/translation/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Translation-model operations of the LINDAT Machine Translation API, operated by UFAL at Charles University. Models are neural MT systems such as CUBBITT, addressed by source-target code.
  name: LINDAT Translation Models API
  slug: charles-models-api
- baseURL: https://lindat.mff.cuni.cz/services/translation/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Root navigation resource of the LINDAT Machine Translation API, returning HAL links to the languages and models collections.
  name: LINDAT Translation Root API
  slug: charles-root-api
- baseURL: https://lindat.mff.cuni.cz/services/udpipe/api
  baseurl_source: declared
  conformant_ops: 1
  description: Public keyless REST API for tokenization, part-of-speech tagging, lemmatization and dependency parsing of CoNLL-U data, operated by UFAL at Charles University. The live service advertised 961 Universa
  name: LINDAT UDPipe API
  slug: lindat-udpipe
- baseURL: https://lindat.mff.cuni.cz/services/nametag/api
  baseurl_source: declared
  conformant_ops: 1
  description: Public keyless REST API for named-entity recognition and tokenization (NameTag 3) operated by UFAL at Charles University via LINDAT/CLARIAH-CZ. The OpenAPI here is derived by API Evangelist from the s
  name: LINDAT NameTag API
  slug: lindat-nametag
- baseURL: https://lindat.mff.cuni.cz/services/morphodita/api
  baseurl_source: declared
  conformant_ops: 1
  description: Public keyless REST API for morphological analysis, morphological generation, part-of-speech tagging and tokenization, principally for Czech, operated by UFAL at Charles University. The OpenAPI here i
  name: LINDAT MorphoDiTa API
  slug: lindat-morphodita
- baseURL: https://lindat.mff.cuni.cz/services/korektor/api
  baseurl_source: declared
  conformant_ops: 1
  description: Public keyless REST API for Czech statistical spellchecking, diacritics generation and ranked correction suggestions, operated by UFAL at Charles University. The OpenAPI here is derived by API Evangel
  name: LINDAT Korektor API
  slug: lindat-korektor
- description: The Charles University Digital Repository (Digitalni repozitar UK), a DSpace instance running on university-owned infrastructure (dspace.cuni.cz resolves to dspace-in-1.is.cuni.cz), exposes a public O
  name: CU Digital Repository OAI-PMH
  slug: digital-repository-oai
- description: The Charles University Research Publications Repository (Repozitar publikacni cinnosti UK), a DSpace instance on university-owned infrastructure, exposes a public OAI-PMH 2.0 endpoint for metadata har
  name: CU Research Publications Repository OAI-PMH
  slug: publications-repository-oai
- description: OAI-PMH 2.0 endpoint of the LINDAT/CLARIAH-CZ digital library operated by UFAL at Charles University, holding language resources and tools back to 2006. The Identify response also carries an olac-arch
  name: LINDAT/CLARIAH-CZ Repository OAI-PMH
  slug: lindat-repository-oai
- description: DSpace 7 HAL+JSON REST API of the LINDAT/CLARIAH-CZ digital library, served from UFAL's own host at Charles University. The root discovery document returns 200 application/hal+json; item collections r
  name: LINDAT/CLARIAH-CZ Repository REST API
  slug: lindat-repository-rest
- description: 'Charles University operates its own Shibboleth SAML 2.0 identity provider. Metadata is served at idp.cuni.cz as application/xml with entityID https://cas.cuni.cz/idp/shibboleth, shibmd:Scope cuni.cz, '
  name: Charles University Shibboleth Identity Provider
  slug: identity-provider
- description: Charles University is a DataCite registrant under provider symbol CUNI, memberType consortium_organization, country CZ, linked to ROR https://ror.org/024d6js02. This is a membership record — a fact ab
  name: DataCite Registrant — Charles University (CUNI)
  slug: datacite-membership
- description: 'Charles University holds two Crossref memberships: 5727, "Charles University in Prague, Karolinum Press" (the university press), and 55007, the Institute of Communication Studies and Journalism in the'
  name: Crossref Membership — Charles University
  slug: crossref-membership
- description: Charles University is registered in the Research Organization Registry as https://ror.org/024d6js02, located in Czechia. Recorded as a registry membership; the ROR API is ROR's own.
  name: ROR Registration — Charles University
  slug: ror-registration
- description: UKAZ, the Charles University library discovery service, is an Ex Libris Primo VE tenancy. ukaz.cuni.cz redirects to cuni.primo.exlibrisgroup.com with institution view id 420CKIS_INST:UKAZ. The tenancy
  name: UKAZ Library Discovery — Ex Libris Primo VE tenancy
  slug: library-discovery-primo
- description: cuni.figshare.com is a Figshare tenancy for Charles University; DNS resolves it by CNAME to figshare.com. The host answered an AWS WAF bot challenge (HTTP 202, empty body) on 2026-09-01, so the tenanc
  name: Charles University Figshare — Figshare tenancy
  slug: figshare-repository
artifact_total: 56
collections:
- collection_type: open
  name: LINDAT Translation languages API
  slug: open-charles-languages-api
- collection_type: open
  name: LINDAT Translation languages models API
  slug: open-charles-models-api
- collection_type: open
  name: LINDAT Translation languages root API
  slug: open-charles-root-api
common:
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-csirt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-csirt-security.txt
- group: design
  href: https://artifacts.apis.io/charles/rules/charles-rules.yml
  title: ''
  type: Spectral
  url: rules/charles-rules.yml
- group: design
  href: https://artifacts.apis.io/charles/rules/charles-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/charles-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/charles/json-ld/charles-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/charles-context.jsonld
- group: design
  href: https://artifacts.apis.io/charles/vocabulary/charles-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/charles-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/charles/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/charles/data-model/charles-data-model.yml
  title: ''
  type: DataModel
  url: data-model/charles-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://csirt.cuni.cz/en/incident_reporting
- group: design
  href: https://artifacts.apis.io/charles/errors/charles-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/charles-problem-types.yml
- group: design
  href: https://artifacts.apis.io/charles/conformance/charles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charles-conformance.yml
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-uvt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-uvt-security.txt
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-is-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-is-security.txt
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-centrumcarolina-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-centrumcarolina-security.txt
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-cczv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-cczv-security.txt
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-bezpecnostni-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-bezpecnostni-security.txt
- group: auth
  href: https://artifacts.apis.io/charles/well-known/charles-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/charles-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/charles/well-known/charles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/charles-well-known.yml
- group: other
  href: https://artifacts.apis.io/charles/hosts/charles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charles-hosts.yml
- group: build
  href: https://artifacts.apis.io/charles/integrations/charles-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/charles-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/charles/vendors/charles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charles-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cuni.cz/UKEN-1.html
- group: docs
  title: ''
  type: Documentation
  url: https://lindat.mff.cuni.cz/en/services
- group: docs
  title: ''
  type: APIReference
  url: https://lindat.mff.cuni.cz/services/udpipe/api-reference.php
- group: other
  title: ''
  type: ResearchRepository
  url: https://lindat.mff.cuni.cz/repository/xmlui/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://ukaz.cuni.cz/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://is.cuni.cz/studium/eng/index.php
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.cuni.cz/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.cuni.cz/AI-36.html
- group: build
  title: ''
  type: AITooling
  url: https://ai.cuni.cz/AI-9.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lindat.mff.cuni.cz/en/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://lindat.mff.cuni.cz/user_feedback
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ufal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UKUK-Repository-Dept
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/univerzita-karlova/
- group: auth
  title: ''
  type: Authentication
  url: https://uvt.cuni.cz/UVTEN-37.html
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.cuni.cz/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/charles/security/charles-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/charles-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/charles/security/charles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charles-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/charles/agentic-access/charles-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/charles-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/charles/conformance/charles-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/charles-education-standards-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/charles/plans/charles-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/charles-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/charles/rate-limits/charles-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/charles-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/charles/finops/charles-finops.yml
  title: ''
  type: FinOps
  url: finops/charles-finops.yml
- group: other
  href: https://artifacts.apis.io/charles/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/charles/terms/charles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charles/eligibility/charles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charles-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/charles/data-license/charles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/charles-data-license.yml
created: '2026-06-03'
description: Charles University (Univerzita Karlova), founded in 1348 in Prague, is the largest and oldest university in Czechia. Unusually for a university, a substantial part of its programmable footprint is genuinely institution-operated rather than a vendor contract running under its name. The Institute of Formal and Applied Linguistics (UFAL) in the Faculty of Mathematics and Physics runs the LINDAT/CLARIAH-CZ research infrastructure and publishes five documented, keyless, production REST APIs on its own host — machine translation, UDPipe (tokenization, tagging, lemmatization and dependency parsing across 961 Universal Dependencies models), NameTag (named-entity recognition), MorphoDiTa (morphological analysis and generation) and Korektor (Czech spellchecking and diacritics). Three DSpace repositories on university-owned infrastructure expose OAI-PMH 2.0, and the LINDAT repository additionally exposes a DSpace 7 HAL REST API. The university operates its own Shibboleth SAML identity
  provider at idp.cuni.cz, registered in the Czech national federation eduID.cz, and is a DataCite registrant (CUNI) and Crossref member. What it does NOT have is a central developer portal, an open-data portal, or any public API over the Study Information System (SIS) or student records — those are gated behind eduID/Shibboleth. Library discovery (UKAZ) is an Ex Libris Primo tenancy and cuni.figshare.com is a Figshare tenancy; both are real institutional relationships whose contracts belong to the vendors.
examples:
- key_count: 4
  name: Charles University Get Language Collection Example
  slug: charles-get-language-collection-example
- key_count: 4
  name: Charles University Get Model Collection Example
  slug: charles-get-model-collection-example
- key_count: 7
  name: Charles University Korektor Suggestions Example
  slug: charles-korektor-suggestions-example
- key_count: 7
  name: Charles University Morphodita Tag Example
  slug: charles-morphodita-tag-example
- key_count: 7
  name: Charles University Nametag Models Example
  slug: charles-nametag-models-example
- key_count: 7
  name: Charles University Nametag Recognize Example
  slug: charles-nametag-recognize-example
- key_count: 4
  name: Charles University Post Model Item Example
  slug: charles-post-model-item-example
- key_count: 7
  name: Charles University Udpipe Process Example
  slug: charles-udpipe-process-example
finops:
- has_sources: true
  method: generated
  name: Charles University Finops
  primary_unit: ''
  service_category: Education
  slug: charles-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/charles.png
json_schemas:
- name: CorrectResponse
  property_count: 3
  slug: charles-correct-response
- name: LanguageResource
  property_count: 3
  slug: charles-language-resource
- name: LanguageResource
  property_count: 3
  slug: charles-language
- name: LanguagesResource
  property_count: 2
  slug: charles-languages-resource
- name: ModelList
  property_count: 2
  slug: charles-model-list
- name: ModelResource
  property_count: 6
  slug: charles-model-resource
- name: ModelResource
  property_count: 6
  slug: charles-model
- name: ModelsResource
  property_count: 2
  slug: charles-models-resource
- name: ProcessRequest
  property_count: 7
  slug: charles-process-request
- name: RecognizeRequest
  property_count: 4
  slug: charles-recognize-request
- name: RootResource
  property_count: 1
  slug: charles-root-resource
- name: ServiceResponse
  property_count: 3
  slug: charles-service-response
- name: SuggestionsResponse
  property_count: 3
  slug: charles-suggestions-response
- name: TokenizeRequest
  property_count: 3
  slug: charles-tokenize-request
json_structures:
- name: Charles University Language Structure
  property_count: 2
  slug: charles-language-structure
- name: Charles University Model Structure
  property_count: 5
  slug: charles-model-structure
jsonld:
- class_count: 8
  name: Charles Context
  property_count: 3
  slug: charles-context
layout: provider
modified: '2026-09-01'
name: Charles University
nav: Providers
network: true
overview: 'Charles University publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including LINDAT Translation Languages API, LINDAT Translation Models API, LINDAT Translation Root API, and 14 more. Tagged areas include University, Higher Education, Education, Research, and Czechia.


  The Charles University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Charles University''s developer surface includes documentation, API reference, support, GitHub presence, authentication, and 42 more developer resources.'
plans:
- name: Charles University Plans Pricing
  plan_count: 2
  slug: charles-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Charles University Rate Limits
  slug: charles-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Charles University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: charles-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 6
  extends: []
  name: Charles University API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: charles-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 18.4
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.5
  coverage:
    artifact_dirs: 31
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 28.0
    contract_quality: 61.6
    developer_ergonomics: 34.3
    discoverability: 82.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.9
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/charles/charles-2026-06-20T174227.png
security:
- kind: domain-security
  name: Charles University Domain Security
  slug: charles-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Charles University Vulnerability Disclosure
  slug: charles-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: charles-nametag-recognize-entities
  slug: charles-nametag-recognize-entities
  url: https://artifacts.apis.io/charles/skills/charles-nametag-recognize-entities.md
- name: charles-process-text-with-model
  slug: charles-process-text-with-model
  url: https://artifacts.apis.io/charles/skills/charles-process-text-with-model.md
- name: charles-translate-text
  slug: charles-translate-text
  url: https://artifacts.apis.io/charles/skills/charles-translate-text.md
slug: charles
tags:
- University
- Higher Education
- Education
- Research
- Czechia
- Europe
- Language Technology
- Natural Language Processing
- Machine Translation
- Research Repository
- Identity Federation
- OAI-PMH
- CLARIN
website: https://www.cuni.cz/UKEN-1.html
---
