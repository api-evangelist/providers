---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 156
  human_in_the_loop: 0
  name: Indian Institute of Technology Kanpur Agentic Access
  operation_count: 290
  slug: iit-kanpur-agentic-access
  summary_line: 290 operations · 156 acting
api_count: 2
apis:
- baseURL: https://libserv.iitk.ac.in/api/v1
  baseurl_source: declared
  description: 'The REST API of the Koha 23.11 integrated library system that the P.K. Kelkar Library self-hosts at libserv.iitk.ac.in. Verified live on 2026-09-01: the spec is served at /api/v1 (Swagger 2.0 on the w'
  name: IIT Kanpur PKK Library Koha REST API
  slug: iit-kanpur-koha-rest-api
- baseURL: https://libserv.iitk.ac.in/cgi-bin/koha/oai.pl
  baseurl_source: declared
  description: 'OAI-PMH 2.0 metadata-harvesting endpoint for the P.K. Kelkar Library catalog, operated on the institution''s own Koha installation. Verified live on 2026-09-01: Identify returns repositoryName "PKK Lib'
  name: IIT Kanpur PKK Library OAI-PMH API
  slug: iit-kanpur-oai-pmh-api
- description: IIT Kanpur's registration in the Research Organization Registry (ROR), identifier https://ror.org/05pjsgx75, active, domain iitk.ac.in, display names "IIT Kanpur" and "IITK". This records a MEMBERSHIP
  name: IIT Kanpur ROR Registry Record
  slug: iit-kanpur-ror-registry-record
- baseURL: https://libserv.iitk.ac.in/api/v1
  baseurl_source: declared
  description: Handle OAuth flows
  name: Indian Institute of Technology Kanpur OAUTH API
  slug: iit-kanpur-oauth-api
- baseURL: https://libserv.iitk.ac.in/api/v1
  baseurl_source: declared
  description: Handle two factor authentication flows
  name: Indian Institute of Technology Kanpur 2 FA API
  slug: iit-kanpur-2-fa-api
artifact_total: 85
collections:
- collection_type: open
  name: Koha REST 2fa API
  slug: open-iit-kanpur-2fa-api
- collection_type: open
  name: Koha REST 2fa article_requests API
  slug: open-iit-kanpur-article-requests-api
- collection_type: open
  name: Koha REST 2fa authorised_value_categories API
  slug: open-iit-kanpur-authorised-value-categories-api
- collection_type: open
  name: Koha REST 2fa authorised_values API
  slug: open-iit-kanpur-authorised-values-api
- collection_type: open
  name: Koha REST 2fa authorities API
  slug: open-iit-kanpur-authorities-api
- collection_type: open
  name: Koha REST 2fa baskets API
  slug: open-iit-kanpur-baskets-api
- collection_type: open
  name: Koha REST 2fa batch_import_profiles API
  slug: open-iit-kanpur-batch-import-profiles-api
- collection_type: open
  name: Koha REST 2fa biblios API
  slug: open-iit-kanpur-biblios-api
- collection_type: open
  name: Koha REST 2fa bookings API
  slug: open-iit-kanpur-bookings-api
- collection_type: open
  name: Koha REST 2fa cash_registers API
  slug: open-iit-kanpur-cash-registers-api
- collection_type: open
  name: Koha REST 2fa cashups API
  slug: open-iit-kanpur-cashups-api
- collection_type: open
  name: Koha REST 2fa checkouts API
  slug: open-iit-kanpur-checkouts-api
- collection_type: open
  name: Koha REST 2fa circulation_rules API
  slug: open-iit-kanpur-circulation-rules-api
- collection_type: open
  name: Koha REST 2fa cities API
  slug: open-iit-kanpur-cities-api
- collection_type: open
  name: Koha REST 2fa clubs API
  slug: open-iit-kanpur-clubs-api
- collection_type: open
  name: Koha REST 2fa desks API
  slug: open-iit-kanpur-desks-api
- collection_type: open
  name: Koha REST 2fa erm_agreements API
  slug: open-iit-kanpur-erm-agreements-api
- collection_type: open
  name: Koha REST 2fa erm_config API
  slug: open-iit-kanpur-erm-config-api
- collection_type: open
  name: Koha REST 2fa erm_counter_files API
  slug: open-iit-kanpur-erm-counter-files-api
- collection_type: open
  name: Koha REST 2fa erm_counter_logs API
  slug: open-iit-kanpur-erm-counter-logs-api
- collection_type: open
  name: Koha REST 2fa erm_counter_registry API
  slug: open-iit-kanpur-erm-counter-registry-api
- collection_type: open
  name: Koha REST 2fa erm_default_usage_reports API
  slug: open-iit-kanpur-erm-default-usage-reports-api
- collection_type: open
  name: Koha REST 2fa erm_documents API
  slug: open-iit-kanpur-erm-documents-api
- collection_type: open
  name: Koha REST 2fa erm_eholdings_packages API
  slug: open-iit-kanpur-erm-eholdings-packages-api
- collection_type: open
  name: Koha REST 2fa erm_eholdings_resources API
  slug: open-iit-kanpur-erm-eholdings-resources-api
- collection_type: open
  name: Koha REST 2fa erm_eholdings_titles API
  slug: open-iit-kanpur-erm-eholdings-titles-api
- collection_type: open
  name: Koha REST 2fa erm_licences API
  slug: open-iit-kanpur-erm-licences-api
- collection_type: open
  name: Koha REST 2fa erm_sushi_service API
  slug: open-iit-kanpur-erm-sushi-service-api
- collection_type: open
  name: Koha REST 2fa erm_usage_data_providers API
  slug: open-iit-kanpur-erm-usage-data-providers-api
- collection_type: open
  name: Koha REST 2fa erm_usage_databases API
  slug: open-iit-kanpur-erm-usage-databases-api
- collection_type: open
  name: Koha REST 2fa erm_usage_items API
  slug: open-iit-kanpur-erm-usage-items-api
- collection_type: open
  name: Koha REST 2fa erm_usage_platforms API
  slug: open-iit-kanpur-erm-usage-platforms-api
- collection_type: open
  name: Koha REST 2fa erm_usage_reports API
  slug: open-iit-kanpur-erm-usage-reports-api
- collection_type: open
  name: Koha REST 2fa erm_usage_titles API
  slug: open-iit-kanpur-erm-usage-titles-api
- collection_type: open
  name: Koha REST 2fa erm_users API
  slug: open-iit-kanpur-erm-users-api
- collection_type: open
  name: Koha REST 2fa funds API
  slug: open-iit-kanpur-funds-api
- collection_type: open
  name: Koha REST 2fa holds API
  slug: open-iit-kanpur-holds-api
- collection_type: open
  name: Koha REST 2fa identity_providers API
  slug: open-iit-kanpur-identity-providers-api
- collection_type: open
  name: Koha REST 2fa ill_backends API
  slug: open-iit-kanpur-ill-backends-api
- collection_type: open
  name: Koha REST 2fa ill_batches API
  slug: open-iit-kanpur-ill-batches-api
- collection_type: open
  name: Koha REST 2fa ill_batchstatuses API
  slug: open-iit-kanpur-ill-batchstatuses-api
- collection_type: open
  name: Koha REST 2fa ill_requests API
  slug: open-iit-kanpur-ill-requests-api
- collection_type: open
  name: Koha REST 2fa import_batches API
  slug: open-iit-kanpur-import-batches-api
- collection_type: open
  name: Koha REST 2fa item_groups API
  slug: open-iit-kanpur-item-groups-api
- collection_type: open
  name: Koha REST 2fa item_types API
  slug: open-iit-kanpur-item-types-api
- collection_type: open
  name: Koha REST 2fa items API
  slug: open-iit-kanpur-items-api
- collection_type: open
  name: Koha REST 2fa jobs API
  slug: open-iit-kanpur-jobs-api
- collection_type: open
  name: Koha REST 2fa libraries API
  slug: open-iit-kanpur-libraries-api
- collection_type: open
  name: Koha REST 2fa macros API
  slug: open-iit-kanpur-macros-api
- collection_type: open
  name: Koha REST 2fa oauth API
  slug: open-iit-kanpur-oauth-api
- collection_type: open
  name: Koha REST 2fa orders API
  slug: open-iit-kanpur-orders-api
- collection_type: open
  name: Koha REST 2fa patron_categories API
  slug: open-iit-kanpur-patron-categories-api
- collection_type: open
  name: Koha REST 2fa patrons API
  slug: open-iit-kanpur-patrons-api
- collection_type: open
  name: Koha REST 2fa preservation API
  slug: open-iit-kanpur-preservation-api
- collection_type: open
  name: Koha REST 2fa quotes API
  slug: open-iit-kanpur-quotes-api
- collection_type: open
  name: Koha REST 2fa recalls API
  slug: open-iit-kanpur-recalls-api
- collection_type: open
  name: Koha REST 2fa return_claims API
  slug: open-iit-kanpur-return-claims-api
- collection_type: open
  name: Koha REST 2fa rotas API
  slug: open-iit-kanpur-rotas-api
- collection_type: open
  name: Koha REST 2fa search_filters API
  slug: open-iit-kanpur-search-filters-api
- collection_type: open
  name: Koha REST 2fa smtp_servers API
  slug: open-iit-kanpur-smtp-servers-api
- collection_type: open
  name: Koha REST 2fa suggestions API
  slug: open-iit-kanpur-suggestions-api
- collection_type: open
  name: Koha REST 2fa tickets API
  slug: open-iit-kanpur-tickets-api
- collection_type: open
  name: Koha REST 2fa transfer_limits API
  slug: open-iit-kanpur-transfer-limits-api
- collection_type: open
  name: Koha REST 2fa vendors API
  slug: open-iit-kanpur-vendors-api
common:
- group: design
  href: https://artifacts.apis.io/iit-kanpur/rules/iit-kanpur-rules.yml
  title: ''
  type: Spectral
  url: rules/iit-kanpur-rules.yml
- group: design
  href: https://artifacts.apis.io/iit-kanpur/rules/iit-kanpur-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/iit-kanpur-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/iit-kanpur/json-ld/iit-kanpur-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iit-kanpur-context.jsonld
- group: design
  href: https://artifacts.apis.io/iit-kanpur/vocabulary/iit-kanpur-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iit-kanpur-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/iit-kanpur/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/iit-kanpur/data-model/iit-kanpur-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iit-kanpur-data-model.yml
- group: design
  href: https://artifacts.apis.io/iit-kanpur/errors/iit-kanpur-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iit-kanpur-problem-types.yml
- group: other
  href: https://artifacts.apis.io/iit-kanpur/hosts/iit-kanpur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iit-kanpur-hosts.yml
- group: other
  href: https://artifacts.apis.io/iit-kanpur/vendors/iit-kanpur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iit-kanpur-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.iitk.ac.in/news
- group: other
  href: https://artifacts.apis.io/iit-kanpur/capabilities/iit-kanpur-capability-edges.yml
  title: Indian Institute of Technology Kanpur Business Capability Map
  type: CapabilityMap
  url: capabilities/iit-kanpur-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/iit-kanpur/agentic-access/iit-kanpur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iit-kanpur-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iit-kanpur/security/iit-kanpur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iit-kanpur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iitk.ac.in/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/indian-institute-of-technology-kanpur/
- group: docs
  title: Koha REST API reference (Swagger UI) for the PKK Library
  type: Documentation
  url: https://libserv.iitk.ac.in/api/v1/.html
- group: docs
  title: Machine-readable Koha REST API specification
  type: APIReference
  url: https://libserv.iitk.ac.in/api/v1/
- group: build
  title: P.K. Kelkar Library catalog (Koha OPAC)
  type: LibraryCatalog
  url: https://libserv.iitk.ac.in/
- group: design
  href: https://artifacts.apis.io/iit-kanpur/conformance/iit-kanpur-conformance.yml
  title: Education-regime domain-standard conformance, probed
  type: Conformance
  url: conformance/iit-kanpur-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/iit-kanpur/plans/iit-kanpur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iit-kanpur-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iit-kanpur/rate-limits/iit-kanpur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iit-kanpur-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iit-kanpur/finops/iit-kanpur-finops.yml
  title: ''
  type: FinOps
  url: finops/iit-kanpur-finops.yml
- group: other
  href: https://artifacts.apis.io/iit-kanpur/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The Indian Institute of Technology Kanpur (IIT Kanpur), founded in 1959 in Kanpur, Uttar Pradesh, is an Institute of National Importance and one of India''s premier engineering and research institutions. It operates no central developer portal, no open-data portal, and no institutional GitHub organization. Its entire verified public programmatic footprint is the P.K. Kelkar (PKK) Library, which self-hosts Koha 23.11 on the institution''s own host libserv.iitk.ac.in and exposes exactly two live machine-readable surfaces: a Koha REST API at /api/v1 whose /public/* subset answers unauthenticated (the rest returns 401), and an OAI-PMH 2.0 metadata-harvesting endpoint serving oai_dc, marc21 and marcxml. Because Koha is open-source software the library runs itself rather than a hosted vendor platform, both surfaces are institution-operated even though the Koha community authored the contract. Two earlier claims in this profile were wrong and are corrected here: the ILS-DI service
  is NOT available — its describe page renders 200 but every actual call returns "ILS-DI is disabled" — and this repository''s 64 apis[] entries were one Koha contract split by tag, presenting a single library API as 64 surfaces. Pingala, the ERP/SIS, is login-gated with no documented public API. No Shibboleth/SAML identity federation, no DataCite or Crossref membership, and no research-data repository were found; the institution is registered in ROR. Numerous student clubs and departments run their own GitHub organizations, but none is institution-operated.'
examples:
- key_count: 3
  name: Indian Institute of Technology Kanpur Get Items Example
  slug: iit-kanpur-get-items-example
- key_count: 3
  name: Indian Institute of Technology Kanpur List Libraries Example
  slug: iit-kanpur-list-libraries-example
finops:
- has_sources: true
  method: generated
  name: Indian Institute of Technology Kanpur Finops
  primary_unit: ''
  service_category: Education
  slug: iit-kanpur-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iit-kanpur.png
json_schemas:
- name: Koha Library Item
  property_count: 50
  slug: iit-kanpur-item
- name: Koha Library Branch
  property_count: 26
  slug: iit-kanpur-library
json_structures:
- name: Indian Institute of Technology Kanpur Item Structure
  property_count: 50
  slug: iit-kanpur-item-structure
- name: Indian Institute of Technology Kanpur Library Structure
  property_count: 26
  slug: iit-kanpur-library-structure
jsonld:
- class_count: 32
  name: Iit Kanpur Context
  property_count: 2
  slug: iit-kanpur-context
layout: provider
modified: '2026-09-01'
name: Indian Institute of Technology Kanpur
nav: Providers
network: true
overview: 'Indian Institute of Technology Kanpur publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including IIT Kanpur PKK Library Koha REST API, IIT Kanpur PKK Library OAI-PMH API, OAUTH API, and 2 more. Tagged areas include Education, Higher Education, University, Institute of Technology, and India.


  The Indian Institute of Technology Kanpur catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Indian Institute of Technology Kanpur''s developer surface includes documentation, API reference, and 21 more developer resources.'
plans:
- name: Indian Institute of Technology Kanpur Plans Pricing
  plan_count: 2
  slug: iit-kanpur-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Indian Institute of Technology Kanpur Rate Limits
  slug: iit-kanpur-rate-limits
rules:
- authorship: derived
  effective_rule_count: 5
  extends: []
  name: Indian Institute of Technology Kanpur — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: iit-kanpur-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Indian Institute of Technology Kanpur API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 3
  slug: iit-kanpur-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 30
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 45.5
    contract_quality: 60.9
    developer_ergonomics: 14.5
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 3.0
      total: 66
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/iit-kanpur/iit-kanpur-2026-06-20T183236.png
security:
- kind: domain-security
  name: Indian Institute of Technology Kanpur Domain Security
  slug: iit-kanpur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: iit-kanpur-checkout-book
  slug: iit-kanpur-checkout-book
  url: https://artifacts.apis.io/iit-kanpur/skills/iit-kanpur-checkout-book.md
- name: iit-kanpur-create-and-view-order
  slug: iit-kanpur-create-and-view-order
  url: https://artifacts.apis.io/iit-kanpur/skills/iit-kanpur-create-and-view-order.md
slug: iit-kanpur
tags:
- Education
- Higher Education
- University
- Institute of Technology
- India
- Research
- Library
- Library Catalog
- Metadata
- Open Access
- OAI-PMH
- Koha
website: https://www.iitk.ac.in/
---
