---
access_model:
  confidence: high
  label: Free · Affiliate-gated, key issued on request
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - probes
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Johns Hopkins University Agentic Access
  operation_count: 52
  slug: johns-hopkins-university-agentic-access
  summary_line: 52 operations
api_count: 2
apis:
- baseURL: https://sis.jhu.edu/api
  baseurl_source: declared
  description: Course and section lookup and advanced search against the Self-Service Public Course Search API, which returns the Johns Hopkins course catalog as JSON. Filterable by school, department, course number
  name: Johns Hopkins University SIS Classes API
  slug: johns-hopkins-university-classes-api
- baseURL: https://sis.jhu.edu/api
  baseurl_source: declared
  description: Reference code lists — schools, terms and departments — from the Self-Service Public Course Search API. The lookup vocabulary that makes the Classes API's filters usable. Requires an API key on the `k
  name: Johns Hopkins University SIS Codes API
  slug: johns-hopkins-university-codes-api
- description: Central API management platform built on MuleSoft Anypoint, where Johns Hopkins developers and consumers view and request access to enterprise integration APIs. The portal answers 200 but its asset ca
  name: JHU API Portal (MuleSoft Anypoint)
  slug: api-portal
- description: Johns Hopkins operates its own Shibboleth SAML 2.0 identity provider and publishes the entity metadata itself at login.jh.edu, scoped to johnshopkins.edu and jh.edu. The same identity is registered in
  name: Johns Hopkins Shibboleth Identity Provider
  slug: identity-federation
- description: 'Project MUSE, operated by Johns Hopkins University Press, exposes an OAI-PMH 2.0 harvesting endpoint that answers Identify, ListMetadataFormats, ListSets and ListRecords with no authentication at all '
  name: Project MUSE OAI-PMH Repository
  slug: project-muse-oai
- description: Institutional research data repository at archive.data.jhu.edu, administered by Johns Hopkins University Data Services within the Sheridan Libraries, running Dataverse software and minting DOIs throug
  name: Johns Hopkins Research Data Repository
  slug: research-data-repository
- description: 'The Johns Hopkins research information portal at pure.johnshopkins.edu, which CNAMEs to jhu.elsevierpure.com. This is an Elsevier Pure tenancy: the researcher profiles, publications and organizational'
  name: Johns Hopkins Research Portal (Elsevier Pure tenancy)
  slug: pure-research-portal
- baseURL: https://api.hub.jhu.edu
  baseurl_source: declared
  description: 'Content endpoints: announcements, articles, events, files, galleries and people.'
  name: Johns Hopkins University Content API
  slug: johns-hopkins-university-content-api
- baseURL: https://api.hub.jhu.edu
  baseurl_source: declared
  description: 'Taxonomy endpoints: the vocabularies used to categorize and attribute Hub content.'
  name: Johns Hopkins University Taxonomy API
  slug: johns-hopkins-university-taxonomy-api
artifact_total: 28
collections:
- collection_type: open
  name: Self-Service Public Course Search API (SIS) Classes API
  slug: open-johns-hopkins-university-classes-api
- collection_type: open
  name: Self-Service Public Course Search API (SIS) Classes Codes API
  slug: open-johns-hopkins-university-codes-api
common:
- group: other
  href: https://artifacts.apis.io/johns-hopkins-university/capabilities/johns-hopkins-university-capability-edges.yml
  title: Johns Hopkins University Business Capability Map
  type: CapabilityMap
  url: capabilities/johns-hopkins-university-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.jhu.edu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.jh.edu/
- group: docs
  title: ''
  type: APIReference
  url: https://api.hub.jhu.edu/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://sis.jhu.edu/api/help
- group: learn
  title: ''
  type: CourseCatalog
  url: https://sis.jhu.edu/api/help
- group: other
  href: https://artifacts.apis.io/johns-hopkins-university/identity-federation/johns-hopkins-university-identity-federation.yml
  title: ''
  type: IdentityFederation
  url: identity-federation/johns-hopkins-university-identity-federation.yml
- group: other
  title: ''
  type: ResearchRepository
  url: https://archive.data.jhu.edu/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.arch.jhu.edu/
- group: other
  title: ''
  type: OpenData
  url: https://dataservices.library.jhu.edu/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://guides.library.jhu.edu/open-access/repositories
- group: other
  title: ''
  type: AIPolicy
  url: https://teaching.jhu.edu/university-teaching-policies/generative-ai/guidelines/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johnshopkins
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jhu-data-services
- group: build
  title: ''
  type: GitHub
  url: https://github.com/JHUAPL
- group: company
  title: ''
  type: Blog
  url: https://hub.jhu.edu/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/johns-hopkins-university/
- group: agent
  href: https://artifacts.apis.io/johns-hopkins-university/agentic-access/johns-hopkins-university-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/johns-hopkins-university-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/johns-hopkins-university/security/johns-hopkins-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johns-hopkins-university-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/johns-hopkins-university/authentication/johns-hopkins-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/johns-hopkins-university-authentication.yml
- group: design
  href: https://artifacts.apis.io/johns-hopkins-university/conformance/johns-hopkins-university-education-standards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/johns-hopkins-university-education-standards-conformance.yml
- group: design
  href: https://artifacts.apis.io/johns-hopkins-university/errors/johns-hopkins-university-errors.yml
  title: ''
  type: Errors
  url: errors/johns-hopkins-university-errors.yml
- group: design
  href: https://artifacts.apis.io/johns-hopkins-university/lifecycle/johns-hopkins-university-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/johns-hopkins-university-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/johns-hopkins-university/plans/johns-hopkins-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/johns-hopkins-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/johns-hopkins-university/rate-limits/johns-hopkins-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/johns-hopkins-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/johns-hopkins-university/finops/johns-hopkins-university-finops.yml
  title: ''
  type: FinOps
  url: finops/johns-hopkins-university-finops.yml
- group: other
  href: https://artifacts.apis.io/johns-hopkins-university/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Johns Hopkins University is a private research university in Baltimore, Maryland, founded in 1876 and ranked #21 in the QS World University Rankings 2026. Its programmable footprint is small but real and, unusually for this cohort, it is genuinely its own: Johns Hopkins operates three APIs on hosts under its own registrable domains and publishes two live machine-readable identity artifacts. The Hub API (api.hub.jhu.edu) serves news, announcements, events, photo galleries and faculty experts from the Hub database across fifteen resource families, and the Self-Service Public Course Search API (sis.jhu.edu/api) returns course catalog data as JSON; both are documented in public but issue keys only to Johns Hopkins affiliates. A MuleSoft Anypoint portal at api.jh.edu fronts integration APIs and is gated entirely. Beyond those, the institution runs a Shibboleth SAML 2.0 identity provider whose metadata it publishes itself at login.jh.edu and which is registered in the InCommon Federation
  with Research and Scholarship and SIRTFI attributes; Project MUSE, operated by Johns Hopkins University Press, answers OAI-PMH 2.0 over 897,938 harvestable records with no authentication at all — the only fully open machine-readable surface the university has. The Johns Hopkins Research Data Repository (archive.data.jhu.edu) is Dataverse software administered by JHU Data Services, and the university''s research portal at pure.johnshopkins.edu is an Elsevier Pure tenancy: both hold Johns Hopkins data, and neither contract is Johns Hopkins engineering. No central public developer portal, no changelog, no deprecation policy and no working status page exist for any of it.'
examples:
- key_count: 3
  name: Johns Hopkins University Advanced Search Example
  slug: johns-hopkins-university-advanced-search-example
- key_count: 4
  name: Johns Hopkins University Hub Article Example
  slug: johns-hopkins-university-hub-article-example
- key_count: 3
  name: Johns Hopkins University Schools Example
  slug: johns-hopkins-university-schools-example
finops:
- has_sources: true
  method: generated
  name: Johns Hopkins University Finops
  primary_unit: ''
  service_category: Education
  slug: johns-hopkins-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/johns-hopkins-university.png
json_schemas:
- name: CodeValue
  property_count: 2
  slug: johns-hopkins-university-code-value
- name: Collection
  property_count: 6
  slug: johns-hopkins-university-collection
- name: Course
  property_count: 36
  slug: johns-hopkins-university-course
- name: Resource
  property_count: 4
  slug: johns-hopkins-university-resource
json_structures:
- name: Johns Hopkins University Course Structure
  property_count: 36
  slug: johns-hopkins-university-course-structure
jsonld:
- class_count: 19
  name: Johns Hopkins University Context
  property_count: 4
  slug: johns-hopkins-university-context
layout: provider
modified: '2026-08-19'
name: Johns Hopkins University
nav: Providers
network: true
overview: 'Johns Hopkins University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including SIS Classes API, SIS Codes API, Content API, and 6 more. Tagged areas include University, Higher Education, Education, United States, and Private Research University.


  The Johns Hopkins University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Johns Hopkins University''s developer surface includes API reference, documentation, GitHub presence, engineering blog, authentication, and 22 more developer resources.'
plans:
- name: Johns Hopkins University Plans Pricing
  plan_count: 2
  slug: johns-hopkins-university-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Johns Hopkins University Rate Limits
  slug: johns-hopkins-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Johns Hopkins University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: johns-hopkins-university-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Johns Hopkins University API Rules
  rule_count: 6
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 2
  slug: johns-hopkins-university-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 18.4
      score: 14.6
      weight: 0.15
    base: 34.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 67.6
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/johns-hopkins-university/johns-hopkins-university-2026-06-20T183755.png
security:
- kind: authentication
  name: Johns Hopkins University Authentication
  slug: johns-hopkins-university-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Johns Hopkins University Domain Security
  slug: johns-hopkins-university-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: johns-hopkins-university
tags:
- University
- Higher Education
- Education
- United States
- Private Research University
- Association of American Universities
- Research
- Research Data
- Course Catalog
- Identity Federation
- OAI-PMH
- Research Repository
- News
website: https://www.jhu.edu/
---
