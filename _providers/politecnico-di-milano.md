---
access_model:
  confidence: high
  label: Free · open, unauthenticated
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Politecnico di Milano Agentic Access
  operation_count: 6
  slug: politecnico-di-milano-agentic-access
  summary_line: 6 operations
api_count: 7
apis:
- description: 'Politecnico di Milano''s membership of IDEM, the Italian academic identity federation run by GARR. The federation aggregate at md.idem.garr.it carries the university''s own IdP entity plus three of its '
  name: IDEM GARR Identity Federation membership
  slug: idem-garr-federation
- description: 'The institution''s entry in the Research Organization Registry, ROR ID 01nffqt88, carrying its canonical name in Italian, English and French and its own domain. ROR''s API is a registry the institution '
  name: ROR registration
  slug: ror-registration
- description: Politecnico di Milano's tenancy of CINECA's IRIS research information platform. The data is the university's; the contract is the vendor's, and it is not saved in this repository. Recorded here becaus
  name: IRIS REST API (CINECA platform tenancy)
  slug: iris-rest
- baseURL: https://www.opendata.polimi.it
  baseurl_source: declared
  description: The DCAT-AP_IT catalogue describing every published dataset.
  name: Politecnico di Milano Catalog API
  slug: politecnico-di-milano-catalog-api
- baseURL: https://www.opendata.polimi.it
  baseurl_source: declared
  description: The CSV and JSON files each dataset is distributed as.
  name: Politecnico di Milano Distributions API
  slug: politecnico-di-milano-distributions-api
- baseURL: https://shibidp.polimi.it
  baseurl_source: contract
  description: SAML 2.0 metadata publication.
  name: Politecnico di Milano Federation API
  slug: politecnico-di-milano-federation-api
- baseURL: https://re.public.polimi.it
  baseurl_source: contract
  description: The six OAI-PMH 2.0 verbs.
  name: Politecnico di Milano Harvesting API
  slug: politecnico-di-milano-harvesting-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/politecnico-di-milano/cli/politecnico-di-milano-cli.yml
  title: ''
  type: CLI
  url: cli/politecnico-di-milano-cli.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloud.garr.it/compute/quick-vdc/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloud.garr.it/
- group: agent
  href: https://artifacts.apis.io/politecnico-di-milano/agentic-access/politecnico-di-milano-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/politecnico-di-milano-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/rules/politecnico-di-milano-rules.yml
  title: ''
  type: Spectral
  url: rules/politecnico-di-milano-rules.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/json-ld/politecnico-di-milano-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/politecnico-di-milano-context.jsonld
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/vocabulary/politecnico-di-milano-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/politecnico-di-milano-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/data-model/politecnico-di-milano-data-model.yml
  title: ''
  type: DataModel
  url: data-model/politecnico-di-milano-data-model.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/errors/politecnico-di-milano-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/politecnico-di-milano-problem-types.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-milano/hosts/politecnico-di-milano-hosts.yml
  title: ''
  type: Hosts
  url: hosts/politecnico-di-milano-hosts.yml
- group: build
  href: https://artifacts.apis.io/politecnico-di-milano/integrations/politecnico-di-milano-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/politecnico-di-milano-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-milano/vendors/politecnico-di-milano-vendors.yml
  title: ''
  type: Vendors
  url: vendors/politecnico-di-milano-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.polimi.it/en/research/news
- group: company
  title: ''
  type: Website
  url: https://www.polimi.it/en/
- group: company
  title: ''
  type: About
  url: https://www.polimi.it/en/the-politecnico
- group: company
  title: ''
  type: Blog
  url: https://www.polimi.it/en/the-politecnico/news
- group: operate
  title: ''
  type: Support
  url: https://www.polimi.it/en/the-politecnico/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polimi.it/en/the-politecnico/communication/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/polimi/
- group: other
  title: ''
  type: OpenData
  url: https://www.opendata.polimi.it/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.opendata.polimi.it/dataset/course_catalog/
- group: other
  title: ''
  type: ResearchRepository
  url: https://re.public.polimi.it/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.politesi.polimi.it/
- group: other
  title: ''
  type: IdentityFederation
  url: https://shibidp.polimi.it/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://www.normativa.polimi.it/fileadmin/user_upload/regolamenti/privacy_e_sicurezza/LG_IA_PTA_v1.0def.pdf
- group: other
  title: ''
  type: AIPolicy
  url: https://www.normativa.polimi.it/privacy-e-sicurezza
- group: auth
  href: https://artifacts.apis.io/politecnico-di-milano/authentication/politecnico-di-milano-authentication.yml
  title: ''
  type: Authentication
  url: authentication/politecnico-di-milano-authentication.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/conformance/politecnico-di-milano-conformance.yml
  title: ''
  type: Conformance
  url: conformance/politecnico-di-milano-conformance.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/vocabulary/politecnico-di-milano-opendata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/politecnico-di-milano-opendata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/errors/politecnico-di-milano-errors.yml
  title: ''
  type: Errors
  url: errors/politecnico-di-milano-errors.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/lifecycle/politecnico-di-milano-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/politecnico-di-milano-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/politecnico-di-milano/rules/politecnico-di-milano-spectral-ruleset.yml
  title: ''
  type: Rules
  url: rules/politecnico-di-milano-spectral-ruleset.yml
- group: build
  href: https://artifacts.apis.io/politecnico-di-milano/examples/politecnico-di-milano-examples.yml
  title: ''
  type: Examples
  url: examples/politecnico-di-milano-examples.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-milano/provenance.yml
  title: ''
  type: Provenance
  url: provenance.yml
- group: auth
  href: https://artifacts.apis.io/politecnico-di-milano/security/politecnico-di-milano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/politecnico-di-milano-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/politecnico-di-milano/plans/politecnico-di-milano-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/politecnico-di-milano-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/politecnico-di-milano/rate-limits/politecnico-di-milano-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/politecnico-di-milano-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/politecnico-di-milano/finops/politecnico-di-milano-finops.yml
  title: ''
  type: FinOps
  url: finops/politecnico-di-milano-finops.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-milano/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/politecnico-di-milano/privacy/politecnico-di-milano-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/politecnico-di-milano-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/politecnico-di-milano/ai-preferences/politecnico-di-milano-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/politecnico-di-milano-ai-preferences.yml
coverage:
  checked: '2026-12-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.polimi.it/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-03'
description: 'Politecnico di Milano is Italy''s largest technical university — engineering, architecture and design — and a public research institution in Milan, ROR 01nffqt88. Like almost every university it is a federation of buyers rather than an API producer: there is no developer portal, no public API key, no status page and no changelog anywhere on polimi.it. What it does operate itself is real and was verified live on 2026-09-01. An open data portal at www.opendata.polimi.it publishes a DCAT-AP_IT catalogue in RDF Turtle describing 25 datasets, each with a CSV and a JSON distribution at a stable unauthenticated URL — all 25 returned 200 and 38,255 rows on probe, covering the course catalogue, enrolments, graduates, mobility, internships, grade distributions and research output under CC BY 4.0. Two separate OAI-PMH 2.0 endpoints are served from its own hosts: Re.Public@Polimi for research products and POLITESI for theses, the latter also harvestable in the DataCite kernel-4 metadata
  schema. It runs its own Shibboleth identity provider, shibidp.polimi.it, whose SAML 2.0 metadata is public and whose entityID is registered in the Italian IDEM GARR federation. Against that, the surfaces it does NOT own are recorded as such: the authenticated IRIS REST API on its repository host is CINECA''s product contract, not the university''s, and api.polimi.it is a live Kong gateway with no publicly routable endpoint behind it. This profile saves contracts only for the surfaces the institution itself operates.'
examples:
- key_count: 1
  name: Politecnico di Milano Opendata Course Catalog
  slug: politecnico-di-milano-opendata-course-catalog
finops:
- has_sources: true
  method: generated
  name: Politecnico di Milano Finops
  primary_unit: ''
  service_category: Education
  slug: politecnico-di-milano-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/politecnico-di-milano.png
json_schemas:
- name: Politecnico di Milano course catalog row
  property_count: 8
  slug: politecnico-di-milano-course-catalog
- name: Politecnico di Milano open data recordset
  property_count: 1
  slug: politecnico-di-milano-opendata-recordset
jsonld:
- class_count: 19
  name: Politecnico Di Milano Context
  property_count: 5
  slug: politecnico-di-milano-context
- class_count: 12
  name: Politecnico Di Milano Opendata Catalog Context
  property_count: 0
  slug: politecnico-di-milano-opendata-catalog
layout: provider
modified: '2026-09-01'
name: Politecnico di Milano
nav: Providers
network: true
overview: 'Politecnico di Milano is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Catalog API, Distributions API, Federation API, and 4 more. Tagged areas include Education, Higher Education, University, Technical University, and Research.


  The Politecnico di Milano catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Politecnico di Milano''s developer surface includes CLI, getting-started guide, documentation, engineering blog, support, authentication, code examples, and 34 more developer resources.'
plans:
- name: Politecnico di Milano Plans Pricing
  plan_count: 2
  slug: politecnico-di-milano-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Politecnico di Milano Rate Limits
  slug: politecnico-di-milano-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Politecnico di Milano API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: politecnico-di-milano-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Politecnico di Milano API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 0
    warn: 3
  slug: politecnico-di-milano-spectral-ruleset
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 18.4
      score: 16.7
      weight: 0.15
    base: 34.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.88
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.0
    catalog_earned_first_party: 5.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 19.1
    contract_governance: 47.0
    contract_quality: 27.9
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 12
      marker_coverage: 100.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/politecnico-di-milano/politecnico-di-milano-2026-06-20T191910.png
security:
- kind: authentication
  name: Politecnico di Milano Authentication
  slug: politecnico-di-milano-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Politecnico di Milano Domain Security
  slug: politecnico-di-milano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: politecnico-di-milano
tags:
- Education
- Higher Education
- University
- Technical University
- Research
- Open Data
- Research Repository
- Course Catalog
- Identity Federation
- OAI-PMH
- Shibboleth
- DCAT
- Italy
- Europe
website: https://www.polimi.it/en/
---
