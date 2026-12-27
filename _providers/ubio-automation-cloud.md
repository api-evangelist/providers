---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for running automation jobs on the Automation Cloud. Clients create jobs against a service, supply initial and deferred inputs, poll job events, retrieve outputs, handle 3-D Secure challenges
  name: UBIO Automation Cloud API
  slug: ubio-automation-cloud-api
- description: Automation Cloud Vault API for exchanging sensitive payment card data for opaque tokens before passing it to automation jobs. Clients obtain a one-time password, then vault a PAN or arbitrary data obj
  name: UBIO Vault API
  slug: ubio-vault-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/ubio-automation-cloud/security/ubio-automation-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubio-automation-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ubio.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ubio.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ubio.ai/terms
- group: docs
  title: ''
  type: APIReference
  url: https://protocol.automationcloud.net/
- group: build
  href: https://artifacts.apis.io/ubio-automation-cloud/packages/ubio-automation-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/ubio-automation-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/ubio-automation-cloud/packages/ubio-automation-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/ubio-automation-cloud-packages.yml
- group: agent
  href: https://artifacts.apis.io/ubio-automation-cloud/well-known/ubio-automation-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubio-automation-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/ubio-automation-cloud/well-known/ubio-automation-cloud-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/ubio-automation-cloud-openid-configuration.json
- group: docs
  href: https://artifacts.apis.io/ubio-automation-cloud/json-schema/ubio-automation-cloud-protocol-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ubio-automation-cloud-protocol-schema.json
- group: auth
  href: https://artifacts.apis.io/ubio-automation-cloud/authentication/ubio-automation-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubio-automation-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/ubio-automation-cloud/errors/ubio-automation-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ubio-automation-cloud-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/ubio-automation-cloud/mcp/ubio-automation-cloud-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ubio-automation-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ubio-automation-cloud/llms/ubio-automation-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubio-automation-cloud-llms.txt
- group: design
  href: https://artifacts.apis.io/ubio-automation-cloud/conformance/ubio-automation-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubio-automation-cloud-conformance.yml
- group: start
  href: https://artifacts.apis.io/ubio-automation-cloud/sandbox/ubio-automation-cloud-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ubio-automation-cloud-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ubio-automation-cloud/conventions/ubio-automation-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubio-automation-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/ubio-automation-cloud/data-model/ubio-automation-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ubio-automation-cloud-data-model.yml
created: '2026-07-17'
description: UBIO (ubio.ai, formerly ub.io) is a London-based, Techstars-backed web automation company. Its Automation Cloud platform runs automation scripts as jobs through a REST API, automating end-to-end website flows such as flight and hotel booking, broadband signup, insurance quotes, and job applications. Developers create jobs with inputs, receive outputs and lifecycle events, and handle deferred inputs and 3-D Secure through official JavaScript/TypeScript client libraries, with the ubio Automation Protocol defining typed input/output schemas for more than 50 automation domains.
image: https://avatars.githubusercontent.com/u/4670990?v=4
json_schemas:
- name: Ubio Automation Cloud Protocol
  property_count: 0
  slug: ubio-automation-cloud-protocol
layout: provider
modified: '2026-07-21'
name: UBIO Automation Cloud
nav: Providers
network: true
overview: 'UBIO Automation Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, Browser Automation, RPA, Travel, and Booking.


  UBIO Automation Cloud''s developer surface includes API reference, authentication, sandbox, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 13.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubio-automation-cloud/ubio-automation-cloud-2026-09-02T164916.png
security:
- kind: authentication
  name: UBIO Automation Cloud Authentication
  slug: ubio-automation-cloud-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: UBIO Automation Cloud Domain Security
  slug: ubio-automation-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ubio-automation-cloud
tags:
- Automation
- Browser Automation
- RPA
- Travel
- Booking
- Job
- Company
website: https://ubio.ai/
---
