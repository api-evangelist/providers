---
access_model:
  confidence: high
  label: Free · Self-serve API key
  onboarding: self-serve
  pricing: free
  public: true
  source:
  - authentication
  - plans
  - rate-limits
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Australian National University Agentic Access
  operation_count: 3
  slug: anu-agentic-access
  summary_line: 3 operations
api_count: 3
apis:
- description: The HAL+JSON REST API of ANU's self-hosted DSpace 7.6.7 repository, reachable anonymously at /server/api for the root and discovery resources; /server/api/core/items returns 401, so the surface is gen
  name: ANU Open Research DSpace REST API
  slug: openresearch-rest
- description: 'ANU''s institutional identity provider, publishing machine-readable SAML 2.0 metadata at a stable URL. entityID https://idp2.anu.edu.au/idp/shibboleth, shibmd:Scope anu.edu.au, OrganizationDisplayName '
  name: ANU Shibboleth Identity Provider (SAML 2.0 metadata)
  slug: identity-federation
- description: ANU's research information portal and public researcher/output profiles, running on Elsevier Pure. This is a genuine institutional fact and one of the few programmable research surfaces ANU has, so th
  name: ANU Research Portal Plus (Elsevier Pure) — TENANT
  slug: research-portal-pure
- baseURL: https://api.quantumnumbers.anu.edu.au
  baseurl_source: declared
  description: OAI-PMH verbs for metadata harvesting.
  name: Australian National University Harvesting API
  slug: anu-harvesting-api
- baseURL: https://qrng.anu.edu.au
  baseurl_source: declared
  description: Retrieval of quantum-generated random values.
  name: Australian National University Random Numbers API
  slug: anu-random-numbers-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/anu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/anu/agentic-access/anu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/anu/rules/anu-rules.yml
  title: ''
  type: Spectral
  url: rules/anu-rules.yml
- group: design
  href: https://artifacts.apis.io/anu/data-model/anu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/anu-data-model.yml
- group: design
  href: https://artifacts.apis.io/anu/errors/anu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anu-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/anu/well-known/anu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anu-well-known.yml
- group: other
  href: https://artifacts.apis.io/anu/hosts/anu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anu-hosts.yml
- group: other
  href: https://artifacts.apis.io/anu/vendors/anu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anu-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.anu.edu.au/
- group: docs
  title: ''
  type: APIReference
  url: https://quantumnumbers.anu.edu.au/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://qrng.anu.edu.au/contact/api-documentation/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/AustralianNationalUniversity
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ANUcybernetics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/the-australian-national-university/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anu.edu.au/disclaimer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anu.edu.au/privacy
- group: other
  title: ''
  type: Copyright
  url: https://www.anu.edu.au/copyright
- group: operate
  title: ''
  type: Support
  url: https://services.anu.edu.au/information-technology
- group: company
  title: ''
  type: Blog
  url: https://www.anu.edu.au/news
- group: other
  title: ''
  type: ResearchRepository
  url: https://openresearch.anu.edu.au/
- group: other
  title: ''
  type: OpenData
  url: https://datacommons.anu.edu.au/DataCommons/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://programsandcourses.anu.edu.au/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp2.anu.edu.au/idp/shibboleth
- group: other
  title: ''
  type: AIPolicy
  url: https://www.anu.edu.au/privacy/training-and-resources/generative-ai-and-data-governance
- group: build
  title: ''
  type: AITooling
  url: https://libguides.anu.edu.au/generative-ai
- group: other
  title: ''
  type: Policies
  url: https://policies.anu.edu.au/
- group: docs
  href: https://artifacts.apis.io/anu/openapi/_original/anu-quantum-numbers-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/anu-quantum-numbers-openapi.yml
- group: docs
  href: https://artifacts.apis.io/anu/json-schema/anu-quantum-numbers-response-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/anu-quantum-numbers-response-schema.json
- group: build
  href: https://artifacts.apis.io/anu/examples/anu-qrng-legacy-uint8-example.json
  title: ''
  type: Examples
  url: examples/anu-qrng-legacy-uint8-example.json
- group: design
  href: https://artifacts.apis.io/anu/rules/anu-rules.yml
  title: ''
  type: Rules
  url: rules/anu-rules.yml
- group: design
  href: https://artifacts.apis.io/anu/vocabulary/anu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anu/json-ld/anu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/anu-context.jsonld
- group: auth
  href: https://artifacts.apis.io/anu/authentication/anu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anu-authentication.yml
- group: design
  href: https://artifacts.apis.io/anu/errors/anu-problem-types.yml
  title: ''
  type: Errors
  url: errors/anu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anu/conformance/anu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anu-conformance.yml
- group: design
  href: https://artifacts.apis.io/anu/lifecycle/anu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/anu-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/anu/security/anu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/anu/plans/anu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/anu/rate-limits/anu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anu/finops/anu-finops.yml
  title: ''
  type: FinOps
  url: finops/anu-finops.yml
- group: other
  href: https://artifacts.apis.io/anu/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/anu/terms/anu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anu-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/anu/ai-preferences/anu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anu-ai-preferences.yml
created: '2026-06-03'
description: 'The Australian National University (ANU) is a public research university in Canberra and a member of the Group of Eight, ranked #27 in the QS World University Rankings order used by this cohort. Like almost every university, ANU is a federation of buyers rather than an API producer: it operates no central developer portal, no institutional API gateway (api.anu.edu.au and developer.anu.edu.au do not resolve), and publishes no OpenAPI for anything. What it does operate is small, real and genuinely its own — the ANU Quantum Numbers (AQN) service serving live quantum random numbers from the ANU Quantum Optics group, a deprecated predecessor endpoint at qrng.anu.edu.au throttled to one request per minute, a self-hosted DSpace 7.6.7 institutional repository exposing a conformant OAI-PMH 2.0 interface across twelve metadata formats plus a HAL+JSON REST API, and a Shibboleth identity provider registered in the Australian Access Federation and interfederated through eduGAIN. ANU is
  a DataCite member in its own right, holding DOI prefix 10.25911 with 25,559 registered DOIs. Its research information portal, by contrast, is an Elsevier Pure tenancy (researchportalplus.anu.edu.au CNAMEs to elsevierpure.com) — ANU''s data on Elsevier''s contract, recorded here as a tenant relationship and deliberately not credited as ANU engineering. Course, timetable and student systems are gated; the widely used ANU timetable tool is student-built by the Computer Science Students'' Association on a non-ANU domain and is not endorsed on ANU''s own timetabling pages.'
examples:
- key_count: 5
  name: Australian National University Qrng Legacy Uint8 Example
  slug: anu-qrng-legacy-uint8-example
- key_count: 2
  name: Australian National University Quantum Numbers Forbidden Example
  slug: anu-quantum-numbers-forbidden-example
- key_count: 6
  name: Australian National University Quantum Numbers Hex16 Example
  slug: anu-quantum-numbers-hex16-example
finops:
- has_sources: true
  method: generated
  name: Australian National University Finops
  primary_unit: ''
  service_category: Education
  slug: anu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anu.png
json_schemas:
- name: LegacyQrngResponse
  property_count: 5
  slug: anu-legacy-qrng-response
- name: ANU Quantum Numbers request parameters
  property_count: 3
  slug: anu-quantum-numbers-request
- name: ANU Quantum Numbers response
  property_count: 5
  slug: anu-quantum-numbers-response
jsonld:
- class_count: 7
  name: Anu Context
  property_count: 7
  slug: anu-context
layout: provider
modified: '2026-09-16'
name: Australian National University
nav: Providers
network: true
overview: 'Australian National University publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Harvesting API, Random Numbers API, and 3 more. Tagged areas include University, Higher Education, Education, Research, and Australia.


  The Australian National University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Australian National University''s developer surface includes API reference, documentation, GitHub presence, support, engineering blog, code examples, authentication, and 36 more developer resources.'
plans:
- name: Australian National University Plans Pricing
  plan_count: 3
  slug: anu-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Australian National University Rate Limits
  slug: anu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 13
  extends: []
  name: Australian National University API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 3
  slug: anu-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.4
      score: 27.2
      weight: 0.15
    base: 41.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.42
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 29.5
    contract_quality: 52.1
    developer_ergonomics: 34.2
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/anu/anu-2026-06-20T172029.png
security:
- kind: authentication
  name: Australian National University Authentication
  slug: anu-authentication
  summary_line: apiKey/none/saml2 · 5 schemes
- kind: domain-security
  name: Australian National University Domain Security
  slug: anu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: anu
tags:
- University
- Higher Education
- Education
- Research
- Australia
- Group of Eight
- Research Repository
- Identity Federation
- Open Access
- Quantum
- Random Numbers
- OAI-PMH
website: https://www.anu.edu.au/
---
