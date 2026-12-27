---
access_model:
  confidence: high
  label: Free · key issued on request by the operating unit
  onboarding: unknown
  pricing: free
  public: false
  source:
  - openapi
  - authentication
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Pennsylvania State University Agentic Access
  operation_count: 28
  slug: pennsylvania-state-university-agentic-access
  summary_line: 28 operations · 6 acting
api_count: 3
apis:
- description: An open OAI-PMH 2.0 harvesting endpoint over Penn State's Electronic Theses and Dissertations Archive, served by the Libraries' own etda_explore application on a psu.edu host. Identify reports reposit
  name: ETDA OAI-PMH Provider
  slug: etda-oai-pmh
- description: Penn State operates its own Shibboleth identity provider and registers it in the InCommon federation under entityID urn:mace:incommon:psu.edu. Penn State SERVES ITS OWN SAML metadata at https://as1.fi
  name: Penn State Identity Federation (InCommon / Shibboleth)
  slug: identity-federation
- baseURL: https://apps.opp.psu.edu/fis-api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: University buildings and their facility attributes. One tag of the Office of Physical Plant's single LionSpaceFIS service; the buildings, campuses, rooms, events and health entries in this file are fi
  name: Pennsylvania State University Buildings API
  slug: pennsylvania-state-university-buildings-api
- baseURL: https://apps.opp.psu.edu/fis-api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Penn State campus reference data, from the Office of Physical Plant LionSpaceFIS service.
  name: Pennsylvania State University Campuses API
  slug: pennsylvania-state-university-campuses-api
- baseURL: https://apps.opp.psu.edu/fis-api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Change events for buildings and rooms, from the Office of Physical Plant LionSpaceFIS service.
  name: Pennsylvania State University Events API
  slug: pennsylvania-state-university-events-api
- baseURL: https://apps.opp.psu.edu/fis-api/v1
  baseurl_source: declared
  description: Service health and status for the LionSpaceFIS facilities service; returns appVersion and appStatus with a database connectivity check. Unauthenticated and live (appVersion 1.14.0, probed 2026-08-30).
  name: Pennsylvania State University Health API
  slug: pennsylvania-state-university-health-api
- baseURL: https://apps.opp.psu.edu/fis-api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Rooms within buildings, from the Office of Physical Plant LionSpaceFIS service.
  name: Pennsylvania State University Rooms API
  slug: pennsylvania-state-university-rooms-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Collections API from Pennsylvania State University — 1 operation(s) for collections.
  name: Pennsylvania State University Collections API
  slug: pennsylvania-state-university-collections-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Dois API from Pennsylvania State University — 2 operation(s) for dois.
  name: Pennsylvania State University Dois API
  slug: pennsylvania-state-university-dois-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Featured Resources API from Pennsylvania State University — 1 operation(s) for featured resources.
  name: Pennsylvania State University Featured Resources API
  slug: pennsylvania-state-university-featured-resources-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Files API from Pennsylvania State University — 1 operation(s) for files.
  name: Pennsylvania State University Files API
  slug: pennsylvania-state-university-files-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Ingest API from Pennsylvania State University — 1 operation(s) for ingest.
  name: Pennsylvania State University Ingest API
  slug: pennsylvania-state-university-ingest-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The organization API from Pennsylvania State University — 2 operation(s) for organization.
  name: Pennsylvania State University Organization API
  slug: pennsylvania-state-university-organization-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The publication API from Pennsylvania State University — 3 operation(s) for publication.
  name: Pennsylvania State University Publication API
  slug: pennsylvania-state-university-publication-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The Uploads API from Pennsylvania State University — 1 operation(s) for uploads.
  name: Pennsylvania State University Uploads API
  slug: pennsylvania-state-university-uploads-api
- baseURL: https://metadata.libraries.psu.edu
  baseurl_source: declared
  description: The user API from Pennsylvania State University — 9 operation(s) for user.
  name: Pennsylvania State University User API
  slug: pennsylvania-state-university-user-api
artifact_total: 56
collections:
- collection_type: open
  name: LionSpaceFIS REST Buildings API
  slug: open-pennsylvania-state-university-buildings-api
- collection_type: open
  name: LionSpaceFIS REST Buildings Campuses API
  slug: open-pennsylvania-state-university-campuses-api
- collection_type: open
  name: LionSpaceFIS REST Buildings Events API
  slug: open-pennsylvania-state-university-events-api
- collection_type: open
  name: LionSpaceFIS REST Buildings Health API
  slug: open-pennsylvania-state-university-health-api
- collection_type: open
  name: LionSpaceFIS REST Buildings Rooms API
  slug: open-pennsylvania-state-university-rooms-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.psu.edu/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.psu.edu/news/rss/rss.xml
- group: other
  href: https://artifacts.apis.io/pennsylvania-state-university/capabilities/pennsylvania-state-university-capability-edges.yml
  title: Pennsylvania State University Business Capability Map
  type: CapabilityMap
  url: capabilities/pennsylvania-state-university-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.psu.edu/
- group: docs
  title: ''
  type: APIReference
  url: https://metadata.libraries.psu.edu/api_docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scholarsphere.psu.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://scholarsphere.psu.edu/
- group: other
  title: ''
  type: ResearchRepository
  url: https://etda.libraries.psu.edu/
- group: other
  title: ''
  type: IdentityFederation
  url: https://as1.fim.psu.edu/idp/shibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://libraries.psu.edu/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://bulletins.psu.edu/
- group: other
  title: ''
  type: OpenData
  url: https://www.datacommons.psu.edu/
- group: other
  title: ''
  type: AIPolicy
  url: https://ai.psu.edu/explore/guidelines
- group: build
  title: ''
  type: AITooling
  url: https://ai.psu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PennState
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/psu-libraries
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.psu.edu/web-privacy-statement
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/penn-state-university/
- group: design
  href: https://artifacts.apis.io/pennsylvania-state-university/conformance/pennsylvania-state-university-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pennsylvania-state-university-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pennsylvania-state-university/authentication/pennsylvania-state-university-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pennsylvania-state-university-authentication.yml
- group: design
  href: https://artifacts.apis.io/pennsylvania-state-university/errors/pennsylvania-state-university-problem-types.yml
  title: ''
  type: Errors
  url: errors/pennsylvania-state-university-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/pennsylvania-state-university/agentic-access/pennsylvania-state-university-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pennsylvania-state-university-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pennsylvania-state-university/security/pennsylvania-state-university-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pennsylvania-state-university-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pennsylvania-state-university/security/pennsylvania-state-university-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pennsylvania-state-university-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pennsylvania-state-university/security/pennsylvania-state-university-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennsylvania-state-university-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pennsylvania-state-university/plans/pennsylvania-state-university-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pennsylvania-state-university-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pennsylvania-state-university/rate-limits/pennsylvania-state-university-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pennsylvania-state-university-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pennsylvania-state-university/finops/pennsylvania-state-university-finops.yml
  title: ''
  type: FinOps
  url: finops/pennsylvania-state-university-finops.yml
- group: other
  href: https://artifacts.apis.io/pennsylvania-state-university/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/pennsylvania-state-university/terms/pennsylvania-state-university-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pennsylvania-state-university-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pennsylvania-state-university/privacy/pennsylvania-state-university-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pennsylvania-state-university-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pennsylvania-state-university/eligibility/pennsylvania-state-university-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pennsylvania-state-university-eligibility.yml
created: '2026-06-03'
description: 'Pennsylvania State University (Penn State) is a public, land-grant research university with its primary campus at University Park, PA, and is ranked #69 in the QS World University Rankings 2025. Its programmable footprint is real but narrow, and it lives almost entirely in University Libraries rather than in central IT. Penn State publishes two genuine first-party OpenAPI descriptions of services it builds and operates itself: the Researcher Metadata Database (RMD), the authority on faculty and research metadata, and ScholarSphere, its self-built institutional repository — both key-gated, both described in OpenAPI 3.0 by the Libraries team that wrote them. Alongside those it runs an open OAI-PMH 2.0 provider over the Electronic Theses and Dissertations Archive, an unauthenticated facilities API from the Office of Physical Plant (LionSpaceFIS), and its own Shibboleth identity provider registered in InCommon. Penn State also authors open-source identity software, including a
  SCIM 2.0 server implementation. What it no longer has is a central developer portal: docs.developer.psu.edu, which catalogued internal REST services such as PSU ID, Academic Course and Cornerstone behind WebAccess single sign-on, now redirects to sites.psu.edu and has been decommissioned. There is no unified API gateway, no shared credential, and no self-service onboarding — each surface issues its own key out of the unit that operates it.'
examples:
- key_count: 2
  name: Pennsylvania State University Gethealth Example
  slug: pennsylvania-state-university-getHealth-example
- key_count: 2
  name: Pennsylvania State University Listbuildings Example
  slug: pennsylvania-state-university-listBuildings-example
- key_count: 6
  name: Pennsylvania State University Listcampuses Example
  slug: pennsylvania-state-university-listCampuses-example
- key_count: 2
  name: Pennsylvania State University Listrooms Example
  slug: pennsylvania-state-university-listRooms-example
- key_count: 6
  name: Pennsylvania State University Rmd Unauthenticated Example
  slug: pennsylvania-state-university-rmd-unauthenticated-example
- key_count: 6
  name: Pennsylvania State University Scholarsphere Unauthenticated Example
  slug: pennsylvania-state-university-scholarsphere-unauthenticated-example
finops:
- has_sources: true
  method: generated
  name: Pennsylvania State University Finops
  primary_unit: ''
  service_category: Education
  slug: pennsylvania-state-university-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pennsylvania-state-university.png
json_schemas:
- name: BuildingEvent
  property_count: 6
  slug: pennsylvania-state-university-building-event
- name: Building
  property_count: 21
  slug: pennsylvania-state-university-building
- name: Campus
  property_count: 6
  slug: pennsylvania-state-university-campus
- name: doi_list
  property_count: 0
  slug: pennsylvania-state-university-doi-list
- name: doi_response
  property_count: 0
  slug: pennsylvania-state-university-doi-response
- name: featuredResource
  property_count: 1
  slug: pennsylvania-state-university-featured-resource
- name: fileMetadata
  property_count: 2
  slug: pennsylvania-state-university-file-metadata
- name: Health
  property_count: 4
  slug: pennsylvania-state-university-health
- name: ingest
  property_count: 5
  slug: pennsylvania-state-university-ingest
- name: PublicationInput
  property_count: 3
  slug: pennsylvania-state-university-publication-input
- name: PublicationPatchResult
  property_count: 2
  slug: pennsylvania-state-university-publication-patch-result
- name: PublicationV1
  property_count: 3
  slug: pennsylvania-state-university-publication-v1
- name: RoomEvent
  property_count: 6
  slug: pennsylvania-state-university-room-event
- name: Room
  property_count: 22
  slug: pennsylvania-state-university-room
- name: successResponse
  property_count: 1
  slug: pennsylvania-state-university-success-response
- name: uploads
  property_count: 2
  slug: pennsylvania-state-university-uploads
json_structures:
- name: Pennsylvania State University Building Structure
  property_count: 21
  slug: pennsylvania-state-university-building-structure
- name: Pennsylvania State University Room Structure
  property_count: 22
  slug: pennsylvania-state-university-room-structure
jsonld:
- class_count: 24
  name: Pennsylvania State University Context
  property_count: 0
  slug: pennsylvania-state-university-context
layout: provider
modified: '2026-10-06'
name: Pennsylvania State University
nav: Providers
network: true
overview: 'Pennsylvania State University publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Buildings API, Campuses API, Events API, and 13 more. Tagged areas include Education, Higher Education, University, Public Research University, and Land Grant.


  The Pennsylvania State University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Pennsylvania State University''s developer surface includes engineering blog, API reference, documentation, authentication, and 28 more developer resources.'
plans:
- name: Pennsylvania State University Plans Pricing
  plan_count: 2
  slug: pennsylvania-state-university-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Pennsylvania State University Rate Limits
  slug: pennsylvania-state-university-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Pennsylvania State University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: pennsylvania-state-university-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Pennsylvania State University API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: pennsylvania-state-university-rules
score:
  band: developing
  composite: 47.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.53
      facet: regulatory
      mean: 18.4
      score: 41.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 65.5
    catalog_earned_first_party: 0.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 63.6
    developer_ergonomics: 37.2
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 47.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 78.6
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 41.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pennsylvania-state-university/pennsylvania-state-university-2026-06-20T191542.png
security:
- kind: authentication
  name: Pennsylvania State University Authentication
  slug: pennsylvania-state-university-authentication
  summary_line: apiKey/none/saml · 5 schemes
- kind: domain-security
  name: Pennsylvania State University Domain Security
  slug: pennsylvania-state-university-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pennsylvania State University Vulnerability Disclosure
  slug: pennsylvania-state-university-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pennsylvania State University Trust Center
  slug: pennsylvania-state-university-trust-center
  summary_line: PCI DSS, HIPAA, GDPR
slug: pennsylvania-state-university
tags:
- Education
- Higher Education
- University
- Public Research University
- Land Grant
- Big Ten
- Research
- Research Data
- Research Repository
- Open Access
- Identity Federation
- Library
- Facilities
- United States
website: https://www.psu.edu/
---
