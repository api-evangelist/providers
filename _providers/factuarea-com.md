---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Factuarea provides invoicing and VeriFactu services via a web application, but no public machine‑readable API contract was found.
  name: Factuarea API
  slug: factuarea-api
- baseURL: https://api.factuarea.com
  baseurl_source: declared
  description: 'Factuarea API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Factuarea API
  slug: factuarea-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Factuarea Com Webhooks
  slug: factuarea-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/factuarea-com/rules/factuarea-com-rules.yml
  title: ''
  type: Spectral
  url: rules/factuarea-com-rules.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/json-ld/factuarea-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/factuarea-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/factuarea-com/vocabulary/factuarea-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/factuarea-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/asyncapi/factuarea-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/factuarea-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/data-model/factuarea-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/factuarea-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/factuarea-com/changelog/factuarea-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/factuarea-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/conventions/factuarea-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/factuarea-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/conventions/factuarea-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/factuarea-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/factuarea-com/security/factuarea-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/factuarea-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/factuarea-com/authentication/factuarea-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factuarea-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.factuarea.com/guides/versioning
- group: design
  href: https://artifacts.apis.io/factuarea-com/lifecycle/factuarea-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/factuarea-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/factuarea-com/conformance/factuarea-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factuarea-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factuarea-com/llms/factuarea-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factuarea-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/factuarea-com/well-known/factuarea-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/factuarea-com-security.txt
- group: agent
  href: https://artifacts.apis.io/factuarea-com/well-known/factuarea-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factuarea-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/factuarea-com/hosts/factuarea-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factuarea-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/factuarea-com/vendors/factuarea-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/factuarea-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.factuarea.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.factuarea.com/signup
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@factuarea/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/factuarea
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.factuarea.com/changelog/launch?nav=news/all
- group: company
  title: ''
  type: Blog
  url: https://factuarea.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.factuarea.com/guides/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.factuarea.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.factuarea.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.factuarea.com/api-reference/tasks/public-api.v1.tasks.create
- group: auth
  href: https://artifacts.apis.io/factuarea-com/security/factuarea-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/factuarea-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/factuarea-com/security/factuarea-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factuarea-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factuarea.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/factuarea/claude-plugins
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.factuarea.com/mcp
  - status: 200
    url: https://factuarea.com/
  reason: partner-login
  state: gated
created: '2026-11-07'
description: Factuarea provides invoicing software for freelancers and small businesses in Spain, offering electronic invoice creation, payment collection, and VeriFactu verification in a single platform. The web‑based solution supports multiple languages, integrates with Spanish tax regulations, and offers a 10‑day free trial without requiring a credit card.
image: https://factuarea.com/images/og/factuarea.png
json_schemas:
- name: GetV1CompaniesCompanyEventsResponse
  property_count: 3
  slug: factuarea-com-get-v1-companies-company-events-response
- name: GetV1CompaniesCompanyPacksPackResponse
  property_count: 1
  slug: factuarea-com-get-v1-companies-company-packs-pack-response
- name: GetV1CompaniesCompanyPacksResponse
  property_count: 3
  slug: factuarea-com-get-v1-companies-company-packs-response
- name: GetV1CompaniesCompanyTaxesResponse
  property_count: 3
  slug: factuarea-com-get-v1-companies-company-taxes-response
- name: PostV1Companies01931B3E7C4A7F2E9A8B3C5D6E7F8A01PacksRequest
  property_count: 11
  slug: factuarea-com-post-v1-companies01931-b3-e7-c4-a7-f2-e9-a8-b3-c5-d6-e7-f8-a01-packs-request
- name: PostV1Companies01931B3E7C4A7F2E9A8B3C5D6E7F8A01PacksResponse
  property_count: 30
  slug: factuarea-com-post-v1-companies01931-b3-e7-c4-a7-f2-e9-a8-b3-c5-d6-e7-f8-a01-packs-response
jsonld:
- class_count: 8
  name: Factuarea Com Context
  property_count: 33
  slug: factuarea-com-context
layout: provider
modified: '2026-11-07'
name: Factuarea
nav: Providers
network: true
overview: 'Factuarea is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, Software, Spain, Fintech, and Software-as-a-Service.


  The Factuarea catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Factuarea''s developer surface includes changelog, authentication, signup flow, engineering blog, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Factuarea API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 1
  slug: factuarea-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 37.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 33.1
    developer_ergonomics: 59.8
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Factuarea Authentication
  slug: factuarea-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Factuarea Domain Security
  slug: factuarea-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Factuarea Vulnerability Disclosure
  slug: factuarea-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: factuarea-com
tags:
- Invoicing
- Software
- Spain
- Fintech
- Software-as-a-Service
website: https://factuarea.com/
---
