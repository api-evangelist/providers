---
access_model:
  confidence: high
  label: Free · No signup, anonymous read
  onboarding: open
  pricing: free
  public: true
  source:
  - authentication
  - plans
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: University of the Witwatersrand Agentic Access
  operation_count: 9
  slug: university-of-the-witwatersrand-agentic-access
  summary_line: 9 operations
api_count: 2
apis:
- baseURL: https://wiredspace.wits.ac.za/server/api
  baseurl_source: declared
  description: HAL/JSON root document of the WIReDSpace DSpace 9.2 REST API, advertising 80 endpoint links including communities, collections, items, discovery, authn and identifiers. Operated by the University of t
  name: WIReDSpace DSpace REST Root API
  slug: university-of-the-witwatersrand-root-api
- baseURL: https://wiredspace.wits.ac.za/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: Top-level and sub-community containers in WIReDSpace, aligned to Wits faculties, schools and research groupings. Anonymous read, paginated HAL collections.
  name: WIReDSpace DSpace REST Communities API
  slug: university-of-the-witwatersrand-communities-api
- baseURL: https://wiredspace.wits.ac.za/server/api
  baseurl_source: declared
  conformant_ops: 1
  description: 'Collections of items within WIReDSpace communities. Repaired on 2026-08-30: this contract had been welded to twenty-one Figshare /collections and /account/collections paths by a per-tag split across t'
  name: WIReDSpace DSpace REST Collections API
  slug: university-of-the-witwatersrand-collections-api
- baseURL: https://wiredspace.wits.ac.za/server/api
  baseurl_source: declared
  description: Individual repository records — theses, dissertations, research articles and reports — each with Dublin Core metadata, bitstreams and a Handle under the 10539 prefix.
  name: WIReDSpace DSpace REST Items API
  slug: university-of-the-witwatersrand-items-api
- baseURL: https://wiredspace.wits.ac.za/server/api
  baseurl_source: declared
  conformant_ops: 2
  description: Browse indexes and the search/discovery endpoint over WIReDSpace holdings, plus an OpenSearch 1.1 description document at /server/opensearch/service.
  name: WIReDSpace DSpace REST Discovery API
  slug: university-of-the-witwatersrand-discovery-api
- baseURL: https://wiredspace.wits.ac.za/server/oai
  baseurl_source: declared
  description: OAI-PMH 2.0 metadata harvesting endpoint for WIReDSpace. Single-endpoint, verb-driven, answering anonymously, advertising thirteen metadata prefixes (oai_dc, qdc, dim, mets, mods, ore, didl, rdf, marc
  name: WIReDSpace OAI-PMH Interface
  slug: university-of-the-witwatersrand-request-api
- description: The Wits research data repository. The hostname opendata.wits.ac.za is the university's and CNAMEs to proxy-eu-01.figshare.com; the DOIs are minted under the Wits DataCite prefix 10.71796 through Data
  name: Wits Open Data Vault (Figshare tenant)
  slug: university-of-the-witwatersrand-open-data-vault
artifact_total: 26
collections:
- collection_type: open
  name: WIReDSpace DSpace REST Collections API
  slug: open-university-of-the-witwatersrand-collections-api
- collection_type: open
  name: WIReDSpace DSpace REST Communities API
  slug: open-university-of-the-witwatersrand-communities-api
- collection_type: open
  name: WIReDSpace DSpace REST Discovery API
  slug: open-university-of-the-witwatersrand-discovery-api
- collection_type: open
  name: WIReDSpace DSpace REST Items API
  slug: open-university-of-the-witwatersrand-items-api
- collection_type: open
  name: WIReDSpace OAI-PMH Interface Request API
  slug: open-university-of-the-witwatersrand-request-api
- collection_type: open
  name: WIReDSpace DSpace REST Root API
  slug: open-university-of-the-witwatersrand-root-api
common:
- group: other
  href: https://artifacts.apis.io/university-of-the-witwatersrand/capabilities/university-of-the-witwatersrand-capability-edges.yml
  title: University of the Witwatersrand Business Capability Map
  type: CapabilityMap
  url: capabilities/university-of-the-witwatersrand-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.wits.ac.za/
- group: company
  title: ''
  type: About
  url: https://www.wits.ac.za/about-wits/
- group: other
  title: ''
  type: ResearchRepository
  url: https://wiredspace.wits.ac.za/
- group: other
  title: ''
  type: OpenData
  url: https://opendata.wits.ac.za/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.wits.ac.za/safss/saml2/idp/metadata.php
- group: build
  title: ''
  type: Library
  url: https://www.wits.ac.za/library/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.wits.ac.za/course-finder/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.wits.ac.za/ai-policies/
- group: company
  title: ''
  type: Blog
  url: https://www.wits.ac.za/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wits.ac.za/site-assets/small-footer/terms-and-conditions-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wits.ac.za/popia/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WitsSoftDev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-the-witwatersrand/
- group: design
  href: https://artifacts.apis.io/university-of-the-witwatersrand/conformance/university-of-the-witwatersrand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-the-witwatersrand-conformance.yml
- group: auth
  href: https://artifacts.apis.io/university-of-the-witwatersrand/authentication/university-of-the-witwatersrand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-the-witwatersrand-authentication.yml
- group: agent
  href: https://artifacts.apis.io/university-of-the-witwatersrand/agentic-access/university-of-the-witwatersrand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-the-witwatersrand-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/university-of-the-witwatersrand/security/university-of-the-witwatersrand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-the-witwatersrand-domain-security.yml
- group: design
  href: https://artifacts.apis.io/university-of-the-witwatersrand/vocabulary/university-of-the-witwatersrand-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-the-witwatersrand-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-the-witwatersrand/json-ld/university-of-the-witwatersrand-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-the-witwatersrand-context.jsonld
- group: design
  href: https://artifacts.apis.io/university-of-the-witwatersrand/rules/university-of-the-witwatersrand-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-the-witwatersrand-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-the-witwatersrand/rules/university-of-the-witwatersrand-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/university-of-the-witwatersrand-jsonschema-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-the-witwatersrand/plans/university-of-the-witwatersrand-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-the-witwatersrand-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-the-witwatersrand/rate-limits/university-of-the-witwatersrand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-the-witwatersrand-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-the-witwatersrand/finops/university-of-the-witwatersrand-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-the-witwatersrand-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-the-witwatersrand/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-the-witwatersrand/terms/university-of-the-witwatersrand-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-the-witwatersrand-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/university-of-the-witwatersrand/ai-preferences/university-of-the-witwatersrand-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/university-of-the-witwatersrand-ai-preferences.yml
created: '2026-06-03'
description: 'The University of the Witwatersrand (Wits) is a public research university in Johannesburg, South Africa (ROR 03rp50x72). Wits operates no central developer portal and no student, timetable or registrar API. What it does operate, on its own domain and its own infrastructure, is WIReDSpace — the institutional repository running DSpace 9.2 — which exposes a HAL/JSON REST API and a complete OAI-PMH 2.0 harvesting interface advertising thirteen metadata formats, both answering anonymous callers. It also runs its own SAML 2.0 identity provider, registered in SAFIRE (the South African Identity Federation) and published to eduGAIN, which serves signed metadata as application/samlmetadata+xml — a genuine machine-readable institutional surface that is almost never catalogued as one. Its research data repository, the Wits Open Data Vault at opendata.wits.ac.za, is a Figshare tenant: the hostname is the university''s and the 214 DOIs under the Wits DataCite prefix 10.71796 are the university''s,
  but the API contract underneath is Figshare''s and is catalogued against Figshare, not against Wits. Everything else in the estate — library discovery, LibGuides, the LMS, student self-service — is vendor software behind authentication. This profile was corrected on 2026-08-30: it previously credited Wits with the generic Figshare v2 API and nine of its tag splits, which were the vendor''s engineering, not the university''s.'
examples:
- key_count: 8
  name: University of the Witwatersrand Getcommunity Example
  slug: university-of-the-witwatersrand-getCommunity-example
- key_count: 3
  name: University of the Witwatersrand Oai Identify Example
  slug: university-of-the-witwatersrand-oai-identify-example
finops:
- has_sources: true
  method: generated
  name: University of the Witwatersrand Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-the-witwatersrand-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-the-witwatersrand.png
json_schemas:
- name: WIReDSpace Community
  property_count: 8
  slug: university-of-the-witwatersrand-community
json_structures:
- name: University of the Witwatersrand Community Structure
  property_count: 6
  slug: university-of-the-witwatersrand-community-structure
jsonld:
- class_count: 15
  name: University Of The Witwatersrand Context
  property_count: 3
  slug: university-of-the-witwatersrand-context
layout: provider
modified: '2026-08-30'
name: University of the Witwatersrand
nav: Providers
network: true
overview: 'University of the Witwatersrand publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including WIReDSpace DSpace REST Root API, WIReDSpace DSpace REST Communities API, WIReDSpace DSpace REST Collections API, and 4 more. Tagged areas include University, Higher Education, Education, Research, and South Africa.


  The University of the Witwatersrand catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  University of the Witwatersrand''s developer surface includes engineering blog, authentication, and 26 more developer resources.'
plans:
- name: University of the Witwatersrand Plans Pricing
  plan_count: 2
  slug: university-of-the-witwatersrand-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: University of the Witwatersrand Rate Limits
  slug: university-of-the-witwatersrand-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: University of the Witwatersrand — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: university-of-the-witwatersrand-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: University of the Witwatersrand API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: university-of-the-witwatersrand-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 18.4
      score: 19.0
      weight: 0.15
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.9
    catalog_earned_first_party: 0.0
    catalog_gap: 56.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 62.1
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-the-witwatersrand/university-of-the-witwatersrand-2026-08-17T082627.png
security:
- kind: authentication
  name: University of the Witwatersrand Authentication
  slug: university-of-the-witwatersrand-authentication
  summary_line: none/session · 2 schemes
- kind: domain-security
  name: University of the Witwatersrand Domain Security
  slug: university-of-the-witwatersrand-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: university-of-the-witwatersrand
tags:
- University
- Higher Education
- Education
- Research
- South Africa
- Africa
- Institutional Repository
- Research Data
- Open Access
- Identity Federation
- OAI-PMH
- DSpace
website: https://www.wits.ac.za/
---
