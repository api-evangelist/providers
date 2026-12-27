---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/cargofy/changelog/cargofy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cargofy-changelog.yml
- group: design
  href: https://artifacts.apis.io/cargofy/conformance/cargofy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cargofy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cargofy/well-known/cargofy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cargofy-well-known.yml
- group: other
  href: https://artifacts.apis.io/cargofy/hosts/cargofy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cargofy-hosts.yml
- group: other
  href: https://artifacts.apis.io/cargofy/vendors/cargofy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cargofy-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cargofy.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cargofy.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://cargofy.com/pricing
- group: start
  title: ''
  type: Login
  url: https://api.cargofy.com/nova/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cargofy.com/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://cargofy.com/release-notes
- group: docs
  title: ''
  type: Documentation
  url: https://help.cargofy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cargofy
- group: auth
  href: https://artifacts.apis.io/cargofy/security/cargofy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargofy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cargofy.com/
- group: commercial
  href: https://artifacts.apis.io/cargofy/terms/cargofy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cargofy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cargofy/eligibility/cargofy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cargofy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cargofy/ai-preferences/cargofy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cargofy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cargofy/data-license/cargofy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cargofy-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://cargofy.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cargofy is a Ukrainian‑American logistics technology firm that develops AI agents, called digital workers, for shippers, freight brokers, carriers and third‑party logistics providers. These agents automate multi‑step logistics workflows, handling tasks such as dispatch, tendering, document processing and shipment tracking across integrated communication and transportation systems.
image: https://s3.amazonaws.com/webflow-prod-assets/6a3d7e3468bb3921beeae97e/6abab6e1902e3b2b5de84aa2_og-image.jpg
layout: provider
modified: '2026-10-07'
name: Cargofy
nav: Providers
network: true
overview: 'Cargofy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Artificial Intelligence, Digital Workers, and Freight.


  Cargofy''s developer surface includes changelog, pricing, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 23.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cargofy/cargofy-2026-11-03T123351.png
security:
- kind: domain-security
  name: Cargofy Domain Security
  slug: cargofy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cargofy
tags:
- Company
- Logistics
- Artificial Intelligence
- Digital Workers
- Freight
- Transportation
- Software-as-a-Service
website: https://cargofy.com/
---
