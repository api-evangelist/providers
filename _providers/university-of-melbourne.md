---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 35.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The University's own Shibboleth identity provider, entityID https://idp.unimelb.edu.au/idp/shibboleth, serving public SAML 2.0 metadata at that URL (verified 200 application/xml, 2026-08-19) with an I
  name: Shibboleth Identity Provider — SAML 2.0 Metadata
  slug: shibboleth-identity-provider
- description: TENANT RELATIONSHIP, recorded deliberately and with no contract saved. melbourne.figshare.com is the University of Melbourne's research data repository, registered with DataCite as client UNIMELB.REPO
  name: Melbourne Data — Research Data Repository (Figshare tenancy)
  slug: melbourne-data-figshare
- description: 'TENANT RELATIONSHIP. An Esri ArcGIS Hub site publishing University of Melbourne campus GIS layers — building, road and tree-canopy footprints. Verified live 2026-08-19: the site returned 200, the DCAT'
  name: Open Spatial Data Portal (Esri ArcGIS Hub tenancy)
  slug: spatial-open-data-arcgis-hub
- description: TENANT RELATIONSHIP. sso.unimelb.edu.au is an Okta Identity Cloud tenancy running under a University vanity hostname. The OpenID Connect discovery document and the RFC 8414 authorization-server metada
  name: University SSO — OpenID Connect Discovery (Okta tenancy)
  slug: sso-okta
- description: TENANT RELATIONSHIP, and a weak one. The University of Melbourne runs a Boomi-based internal API management programme and developer portal for staff and students. It is gated behind University authent
  name: Internal API Management Programme (Boomi tenancy) — Gated
  slug: boomi-internal-api-portal
- baseURL: https://minerva-access.unimelb.edu.au/server/api
  baseurl_source: contract
  conformant_ops: 0
  description: Repository content hierarchy
  name: University of Melbourne Core API
  slug: university-of-melbourne-core-api
- baseURL: https://sudo.eresearch.unimelb.edu.au/api/v2
  baseurl_source: declared
  description: Spatial datasets held in the observatory
  name: University of Melbourne Datasets API
  slug: university-of-melbourne-datasets-api
- baseURL: https://minerva-access.unimelb.edu.au/server/api
  baseurl_source: contract
  conformant_ops: 1
  description: HAL root document
  name: University of Melbourne Discovery API
  slug: university-of-melbourne-discovery-api
- baseURL: https://minerva-access.unimelb.edu.au/server/oai/request
  baseurl_source: declared
  description: Open Archives Initiative Protocol for Metadata Harvesting 2.0
  name: University of Melbourne OAI PMH API
  slug: university-of-melbourne-oai-pmh-api
artifact_total: 27
common:
- group: company
  title: ''
  type: Website
  url: https://www.unimelb.edu.au/
- group: other
  title: ''
  type: OpenData
  url: https://sudo.eresearch.unimelb.edu.au/
- group: other
  title: ''
  type: ResearchRepository
  url: https://minerva-access.unimelb.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.unimelb.edu.au/idp/shibboleth
- group: other
  title: ''
  type: ResearchComputing
  url: https://dashboard.hpc.unimelb.edu.au/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://handbook.unimelb.edu.au/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.unimelb.edu.au/generative-ai-taskforce
- group: auth
  title: ''
  type: Authentication
  url: https://sso.unimelb.edu.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.unimelb.edu.au/strategy/governance/compliance-obligations/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.unimelb.edu.au/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/unimelb
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/school/university-of-melbourne/
- group: docs
  href: https://artifacts.apis.io/university-of-melbourne/openapi/_original/university-of-melbourne-sudo-geonode-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-melbourne-sudo-geonode-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-melbourne/openapi/_original/university-of-melbourne-minerva-access-dspace-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-melbourne-minerva-access-dspace-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-melbourne/openapi/_original/university-of-melbourne-minerva-access-oai-pmh-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/university-of-melbourne-minerva-access-oai-pmh-openapi.yml
- group: docs
  href: https://artifacts.apis.io/university-of-melbourne/json-schema/university-of-melbourne-sudo-dataset.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-melbourne-sudo-dataset.json
- group: docs
  href: https://artifacts.apis.io/university-of-melbourne/json-schema/university-of-melbourne-minerva-access-community.json
  title: ''
  type: JSONSchema
  url: json-schema/university-of-melbourne-minerva-access-community.json
- group: build
  href: https://artifacts.apis.io/university-of-melbourne/examples/README.md
  title: ''
  type: Examples
  url: examples/README.md
- group: auth
  href: https://artifacts.apis.io/university-of-melbourne/authentication/university-of-melbourne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-melbourne-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-melbourne/scopes/university-of-melbourne-scopes.yml
  title: ''
  type: Scopes
  url: scopes/university-of-melbourne-scopes.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/errors/university-of-melbourne-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-melbourne-errors.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/conformance/university-of-melbourne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-melbourne-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/vocabulary/university-of-melbourne-oai-metadata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/university-of-melbourne-oai-metadata-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/rules/university-of-melbourne-rules.yml
  title: ''
  type: Rules
  url: rules/university-of-melbourne-rules.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/lifecycle/university-of-melbourne-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-melbourne-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-melbourne/json-ld/university-of-melbourne-organization.jsonld
  title: ''
  type: JSONLD
  url: json-ld/university-of-melbourne-organization.jsonld
- group: auth
  href: https://artifacts.apis.io/university-of-melbourne/security/university-of-melbourne-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-melbourne-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-melbourne/security/university-of-melbourne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-melbourne-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-melbourne/plans/university-of-melbourne-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-melbourne-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-melbourne/rate-limits/university-of-melbourne-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-melbourne-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-melbourne/finops/university-of-melbourne-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-melbourne-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-melbourne/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'The University of Melbourne is Australia''s leading research university, a Group of Eight member founded in 1853 and ranked in the world top 25. Its programmable footprint is small, unmarketed and genuinely its own in two places — which is more than most of this cohort can say. The institution operates a public, unauthenticated JSON API over 7,417 spatial datasets in the Spatial Urban Data Observatory (GeoNode, on unimelb.edu.au), and it runs Minerva Access — a self-hosted DSpace 7.6 repository on its own ITS infrastructure — exposing both a HAL+JSON REST API and an OAI-PMH 2.0 harvesting endpoint whose fourteen metadata formats include two the Library built itself (`umbl`, and a `trove` crosswalk for the National Library of Australia). It also operates its own Shibboleth SAML 2.0 identity provider, registered in the Australian Access Federation and reachable as public metadata. None of these is documented as a product: there is no developer portal, no OpenAPI, no changelog,
  no status page, no rate-limit signal and no support channel for any of them, and the University publishes no machine-readable contract for anything it runs. Everything else that looks like a University of Melbourne API is a tenancy — Melbourne Data on Figshare, the open spatial portal on Esri ArcGIS Hub, web SSO on Okta, the internal API programme on Boomi. Those relationships are recorded here with `x-operator: tenant` and no vendor contract is stored under this slug.'
examples:
- key_count: 4
  name: University of Melbourne Arcgis Hub Ogc Records Example
  slug: university-of-melbourne-arcgis-hub-ogc-records-example
- key_count: 3
  name: University of Melbourne Minerva Access Communities Example
  slug: university-of-melbourne-minerva-access-communities-example
- key_count: 6
  name: University of Melbourne Minerva Access Root Example
  slug: university-of-melbourne-minerva-access-root-example
- key_count: 31
  name: University of Melbourne Sso Openid Configuration Example
  slug: university-of-melbourne-sso-openid-configuration-example
- key_count: 5
  name: University of Melbourne Sudo Datasets Example
  slug: university-of-melbourne-sudo-datasets-example
finops:
- has_sources: true
  method: generated
  name: University of Melbourne Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-melbourne-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-melbourne.png
json_schemas:
- name: Minerva Access Community
  property_count: 8
  slug: university-of-melbourne-minerva-access-community
- name: SUDO Dataset
  property_count: 65
  slug: university-of-melbourne-sudo-dataset
jsonld:
- class_count: 29
  name: University Of Melbourne Context
  property_count: 3
  slug: university-of-melbourne-context
- class_count: 0
  name: University Of Melbourne Organization Context
  property_count: 0
  slug: university-of-melbourne-organization
layout: provider
mcp_servers:
- description: Remote MCP server at api.edu.au over HTTP; 10 tools listed.
  name: University of Melbourne MCP Server
  slug: university-of-melbourne
modified: '2026-09-16'
name: University of Melbourne
nav: Providers
network: true
overview: 'University of Melbourne publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Core API, Datasets API, Discovery API, and 6 more. Tagged areas include University, Higher Education, Education, Australia, and Group of Eight.


  The University of Melbourne catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  University of Melbourne''s developer surface includes authentication, GitHub presence, code examples, and 29 more developer resources.'
plans:
- name: University of Melbourne Plans Pricing
  plan_count: 2
  slug: university-of-melbourne-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: University of Melbourne Rate Limits
  slug: university-of-melbourne-rate-limits
rules:
- authorship: derived
  effective_rule_count: 0
  extends: []
  name: University of Melbourne API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: university-of-melbourne-rules
scopes:
- name: University of Melbourne Scopes
  scope_count: 7
  slug: university-of-melbourne-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.66
      facet: regulatory
      mean: 18.4
      score: 42.8
      weight: 0.15
    base: 26.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.5
    catalog_earned_first_party: 5.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 33.3
    contract_quality: 29.1
    developer_ergonomics: 18.6
    discoverability: 65.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/university-of-melbourne/university-of-melbourne-2026-06-20T200206.png
security:
- kind: authentication
  name: University of Melbourne Authentication
  slug: university-of-melbourne-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: University of Melbourne Domain Security
  slug: university-of-melbourne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Melbourne Vulnerability Disclosure
  slug: university-of-melbourne-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-melbourne
tags:
- University
- Higher Education
- Education
- Australia
- Group of Eight
- Research
- Research Data
- Research Repository
- Open Data
- Geospatial
- Identity Federation
- Library
website: https://www.unimelb.edu.au/
---
