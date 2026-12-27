---
access_model:
  confidence: high
  label: Free · Keyless for PV_Live reads, registration for PV_Forecast
  onboarding: open
  pricing: free
  public: true
  source:
  - authentication
  - probed
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 29.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 3
  name: University of Sheffield Agentic Access
  operation_count: 51
  slug: university-of-sheffield-agentic-access
  summary_line: 51 operations · 21 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: The institution's own SAML 2.0 identity provider, entityID https://idp.shef.ac.uk/shibboleth, serving live Shibboleth metadata from Sheffield's own domain. Machine-readable, institution-operated by de
  name: University of Sheffield Shibboleth Identity Provider
  slug: shibboleth-idp
- description: ORDA is the University of Sheffield's research data repository at orda.shef.ac.uk. The records, the DOIs and the curation are Sheffield's; the platform and the API contract are figshare's. Sheffield i
  name: ORDA — Online Research Data (figshare tenant)
  slug: orda
- description: White Rose Research Online is the shared open-access outputs repository of the Universities of Leeds, Sheffield and York, running on EPrints and administered by the White Rose consortium rather than b
  name: White Rose Research Online OAI-PMH
  slug: wrro-oai
- description: White Rose eTheses Online is the shared electronic theses repository of the same three universities, running on EPrints. Its OAI-PMH 2.0 interface Identifies as "White Rose eTheses Online" and harvest
  name: White Rose eTheses Online OAI-PMH
  slug: wreo-oai
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The admin API from University of Sheffield — 7 operation(s) for admin.
  name: University of Sheffield Admin API
  slug: university-of-sheffield-admin-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The api-auth API from University of Sheffield — 3 operation(s) for api-auth.
  name: University of Sheffield API Auth API
  slug: university-of-sheffield-api-auth-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The auth API from University of Sheffield — 6 operation(s) for auth.
  name: University of Sheffield Auth API
  slug: university-of-sheffield-auth-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The health API from University of Sheffield — 2 operation(s) for health.
  name: University of Sheffield Health API
  slug: university-of-sheffield-health-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The metrics API from University of Sheffield — 1 operation(s) for metrics.
  name: University of Sheffield Metrics API
  slug: university-of-sheffield-metrics-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: PV_Forecast API endpoints.
  name: University of Sheffield Pvforecast API
  slug: university-of-sheffield-pvforecast-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: PV_Live API endpoints.
  name: University of Sheffield Pvlive API
  slug: university-of-sheffield-pvlive-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: PV_Live EU API endpoints.
  name: University of Sheffield Pvlive Eu API
  slug: university-of-sheffield-pvlive-eu-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The User API from University of Sheffield — 7 operation(s) for user.
  name: University of Sheffield User API
  slug: university-of-sheffield-user-api
- baseURL: https://api.solar.sheffield.ac.uk
  baseurl_source: declared
  description: The users API from University of Sheffield — 2 operation(s) for users.
  name: University of Sheffield Users API
  slug: university-of-sheffield-users-api
artifact_total: 32
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hpc.shef.ac.uk/en/latest/quickstart/index.html
- group: agent
  href: https://artifacts.apis.io/university-of-sheffield/agentic-access/university-of-sheffield-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/university-of-sheffield-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/rules/university-of-sheffield-rules.yml
  title: ''
  type: Spectral
  url: rules/university-of-sheffield-rules.yml
- group: agent
  href: https://artifacts.apis.io/university-of-sheffield/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/data-model/university-of-sheffield-data-model.yml
  title: ''
  type: DataModel
  url: data-model/university-of-sheffield-data-model.yml
- group: operate
  href: https://artifacts.apis.io/university-of-sheffield/lifecycle/university-of-sheffield-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/university-of-sheffield-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://api.solar.sheffield.ac.uk/pvlive/uptime
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/errors/university-of-sheffield-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/university-of-sheffield-problem-types.yml
- group: other
  href: https://artifacts.apis.io/university-of-sheffield/hosts/university-of-sheffield-hosts.yml
  title: ''
  type: Hosts
  url: hosts/university-of-sheffield-hosts.yml
- group: build
  href: https://artifacts.apis.io/university-of-sheffield/integrations/university-of-sheffield-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/university-of-sheffield-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/university-of-sheffield/vendors/university-of-sheffield-vendors.yml
  title: ''
  type: Vendors
  url: vendors/university-of-sheffield-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sheffield.ac.uk/news
- group: other
  title: ''
  type: Leadership
  url: https://sheffield.ac.uk/international/contact/team
- group: company
  title: ''
  type: Blog
  url: https://sheffield.ac.uk/news
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/SheffieldSolar/PV_Live-API/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.sheffield.ac.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://api.solar.sheffield.ac.uk/redoc
- group: docs
  title: ''
  type: Documentation
  url: https://www.solar.sheffield.ac.uk/api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sheffield.ac.uk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sheffield.ac.uk/privacy
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.shef.ac.uk/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://orda.shef.ac.uk/
- group: other
  title: ''
  type: ResearchRepository
  url: https://eprints.whiterose.ac.uk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://find.shef.ac.uk/
- group: other
  title: ''
  type: ResearchComputing
  url: https://docs.hpc.shef.ac.uk/en/latest/
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.sheffield.ac.uk/it-services/research/hpc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SheffieldUni
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/rcgsheffield
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/RSE-Sheffield
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/SheffieldSolar
- group: operate
  title: ''
  type: Support
  url: https://api.solar.sheffield.ac.uk/pvlive/contact
- group: operate
  title: ''
  type: Status
  url: https://api.solar.sheffield.ac.uk/pvlive/uptime
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-sheffield/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/sheffielduni
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/conformance/university-of-sheffield-conformance.yml
  title: ''
  type: Conformance
  url: conformance/university-of-sheffield-conformance.yml
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/lifecycle/university-of-sheffield-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/university-of-sheffield-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/university-of-sheffield/errors/university-of-sheffield-errors.yml
  title: ''
  type: Errors
  url: errors/university-of-sheffield-errors.yml
- group: auth
  href: https://artifacts.apis.io/university-of-sheffield/authentication/university-of-sheffield-authentication.yml
  title: ''
  type: Authentication
  url: authentication/university-of-sheffield-authentication.yml
- group: auth
  href: https://artifacts.apis.io/university-of-sheffield/security/university-of-sheffield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-sheffield-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-sheffield/plans/university-of-sheffield-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/university-of-sheffield-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/university-of-sheffield/rate-limits/university-of-sheffield-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/university-of-sheffield-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-sheffield/finops/university-of-sheffield-finops.yml
  title: ''
  type: FinOps
  url: finops/university-of-sheffield-finops.yml
- group: other
  href: https://artifacts.apis.io/university-of-sheffield/review.yml
  title: ''
  type: Review
  url: review.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-sheffield/terms/university-of-sheffield-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/university-of-sheffield-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/university-of-sheffield/privacy/university-of-sheffield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/university-of-sheffield-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/university-of-sheffield/eligibility/university-of-sheffield-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/university-of-sheffield-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/university-of-sheffield/data-license/university-of-sheffield-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/university-of-sheffield-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rcgsheffield/skills
coverage:
  checked: '2026-12-11'
  detail: The only discovered OpenAPI spec is for Sheffield Solar, not the university, so no API contract belongs to University of Sheffield.
  evidence:
  - status: 200
    url: https://api.solar.sheffield.ac.uk/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-06-03'
description: 'The University of Sheffield is a public research university in Sheffield, United Kingdom, and a member of the Russell Group. Its programmable footprint is small, decentralised and mostly indirect, and this profile says so rather than padding it. There is no central developer portal, no API gateway, no self-service key issuance and no documented course, timetable or student-information API. What the institution genuinely operates is one first-party research API — the Sheffield Solar API at api.solar.sheffield.ac.uk, which publishes its own OpenAPI 3.1 document and serves keyless PV_Live estimates of GB solar generation — and its own Shibboleth SAML identity provider at idp.shef.ac.uk, the authentication surface through which every bought platform is reached. Everything else that looks like a Sheffield API is a vendor''s contract running under Sheffield''s name: ORDA is figshare, White Rose Research Online and White Rose eTheses Online are EPrints instances shared with Leeds
  and York, and library discovery is Ex Libris Primo. Those are recorded here as tenant relationships, which they are, and not as Sheffield engineering, which they are not.'
examples:
- key_count: 6
  name: University of Sheffield Pvforecast Auth Required Example
  slug: university-of-sheffield-pvforecast-auth-required-example
- key_count: 6
  name: University of Sheffield Pvlive Gsp Example
  slug: university-of-sheffield-pvlive-gsp-example
- key_count: 6
  name: University of Sheffield Pvlive Peakgeneration Example
  slug: university-of-sheffield-pvlive-peakgeneration-example
- key_count: 6
  name: University of Sheffield Pvlive Pes List Example
  slug: university-of-sheffield-pvlive-pes-list-example
finops:
- has_sources: true
  method: generated
  name: University of Sheffield Finops
  primary_unit: ''
  service_category: Education
  slug: university-of-sheffield-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/university-of-sheffield.png
json_schemas:
- name: PVLiveGenerationRow
  property_count: 4
  slug: university-of-sheffield-pvlive-generation-row
- name: SheffieldSolarTabularResponse
  property_count: 2
  slug: university-of-sheffield-pvlive-response
jsonld:
- class_count: 4
  name: University Of Sheffield Context
  property_count: 5
  slug: university-of-sheffield-context
layout: provider
modified: '2026-10-06'
name: University of Sheffield
nav: Providers
network: true
overview: 'University of Sheffield publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Admin API, API Auth API, Auth API, and 11 more. Tagged areas include University, Higher Education, Education, United Kingdom, and Russell Group.


  The University of Sheffield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Sheffield''s developer surface includes getting-started guide, engineering blog, API reference, documentation, support, status page, authentication, and 41 more developer resources.'
plans:
- name: University of Sheffield Plans Pricing
  plan_count: 2
  slug: university-of-sheffield-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: University of Sheffield Rate Limits
  slug: university-of-sheffield-rate-limits
rules:
- authorship: derived
  effective_rule_count: 10
  extends: []
  name: University of Sheffield API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 7
  slug: university-of-sheffield-rules
scopes:
- name: University of Sheffield Scopes
  scope_count: 0
  slug: university-of-sheffield-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 18.4
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.11
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 34.0
    contract_governance: 29.5
    contract_quality: 56.7
    developer_ergonomics: 62.1
    discoverability: 69.6
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/university-of-sheffield/university-of-sheffield-2026-06-20T200244.png
security:
- kind: authentication
  name: University of Sheffield Authentication
  slug: university-of-sheffield-authentication
  summary_line: oauth2/apiKey/http/saml2 · 5 schemes
- kind: domain-security
  name: University of Sheffield Domain Security
  slug: university-of-sheffield-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: university-of-sheffield-admin-submit-user
  slug: university-of-sheffield-admin-submit-user
  url: https://artifacts.apis.io/university-of-sheffield/skills/university-of-sheffield-admin-submit-user.md
- name: university-of-sheffield-auth-register-login
  slug: university-of-sheffield-auth-register-login
  url: https://artifacts.apis.io/university-of-sheffield/skills/university-of-sheffield-auth-register-login.md
- name: university-of-sheffield-login
  slug: university-of-sheffield-login
  url: https://artifacts.apis.io/university-of-sheffield/skills/university-of-sheffield-login.md
slug: university-of-sheffield
tags:
- University
- Higher Education
- Education
- United Kingdom
- Russell Group
- Research Data
- Open Access
- OAI-PMH
- Identity Federation
- Solar Energy
- Energy Data
- Research Computing
website: https://www.sheffield.ac.uk/
---
