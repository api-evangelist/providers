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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://paxcheck-app-dev.staging.zamna.com
  baseurl_source: declared
  description: The Session API from Zamna — 9 operation(s) for session.
  name: Zamna Session API
  slug: zamna-session-api
- baseURL: https://paxcheck-app-dev.staging.zamna.com
  baseurl_source: declared
  description: The Start API from Zamna — 1 operation(s) for start.
  name: Zamna Start API
  slug: zamna-start-api
- baseURL: https://paxcheck-app-dev.staging.zamna.com
  baseurl_source: declared
  description: The Start With Booking Id And Surname API from Zamna — 1 operation(s) for start with booking id and surname.
  name: Zamna Start With Booking Id And Surname API
  slug: zamna-start-with-booking-id-and-surname-api
- baseURL: https://paxcheck-app-dev.staging.zamna.com
  baseurl_source: declared
  description: The Start2 API from Zamna — 1 operation(s) for start2.
  name: Zamna Start2 API
  slug: zamna-start2-api
artifact_total: 12
collections:
- collection_type: open
  name: Zamna Ready To Fly Session API
  slug: open-zamna-session-api
- collection_type: open
  name: Zamna Ready To Fly Session Start API
  slug: open-zamna-start-api
- collection_type: open
  name: Zamna Ready To Fly Session Start With Booking Id And Surname API
  slug: open-zamna-start-with-booking-id-and-surname-api
- collection_type: open
  name: Zamna Ready To Fly Session Start2 API
  slug: open-zamna-start2-api
common:
- group: auth
  href: https://artifacts.apis.io/zamna/security/zamna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zamna-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zamna/authentication/zamna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zamna-authentication.yml
- group: company
  title: ''
  type: Website
  url: http://zamna.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.zamna.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.zamna.com/
- group: docs
  title: ''
  type: APIReference
  url: https://paxcheck-app-dev.staging.zamna.com/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.zamna.com/start/
- group: agent
  href: https://artifacts.apis.io/zamna/mcp/zamna-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zamna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zamna/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zamna/llms/zamna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zamna-llms.txt
- group: other
  href: https://artifacts.apis.io/zamna/overlays/zamna-paxcheck-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zamna-paxcheck-overlay.yaml
- group: design
  href: https://artifacts.apis.io/zamna/conformance/zamna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zamna-conformance.yml
- group: design
  href: https://artifacts.apis.io/zamna/errors/zamna-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zamna-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zamna/lifecycle/zamna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zamna-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zamna/conventions/zamna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zamna-conventions.yml
- group: start
  href: https://artifacts.apis.io/zamna/sandbox/zamna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zamna-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zamna/components/zamna-components.yml
  title: ''
  type: Components
  url: components/zamna-components.yml
- group: design
  href: https://artifacts.apis.io/zamna/data-model/zamna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zamna-data-model.yml
created: '2026-07-17'
description: Zamna is a GDPR-compliant digital identity and passenger-data verification platform for the aviation and travel industry, used by airlines, airports, ground handlers and governments to verify passport, visa and health documents before a traveler reaches the airport. Its Ready To Fly (PaxCheck) API stitches passenger sessions, document recognition and consent capture into airline systems, while the Checklist API resolves live travel rules into localized, per-passenger requirements and a pluggable WebView drives the MMB/OLCI flows. Zamna has verified over 60 million travel identities across 179+ countries and integrates with airline PSS/DCS platforms such as Amadeus Altea, Navitaire and Sabre.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zamna.png
layout: provider
modified: '2026-07-21'
name: Zamna
nav: Providers
network: true
overview: 'Zamna publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Session API, Start API, Start With Booking Id And Surname API, and 1 more. Tagged areas include Company, Aviation, Travel, Identity Verification, and Digital Identity.


  The Zamna catalog on APIs.io includes 1 Spectral governance ruleset.


  Zamna''s developer surface includes authentication, documentation, API reference, getting-started guide, sandbox, and 13 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Zamna API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 4
  slug: zamna-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 51.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zamna/zamna-2026-09-02T171446.png
security:
- kind: authentication
  name: Zamna Authentication
  slug: zamna-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zamna Domain Security
  slug: zamna-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Complete a Ready To Fly passenger check
  slug: zamna-ready-to-fly-passenger-check
  url: https://artifacts.apis.io/zamna/skills/zamna-ready-to-fly-passenger-check.md
slug: zamna
tags:
- Company
- Aviation
- Travel
- Identity Verification
- Digital Identity
- Passenger Processing
- Airlines
- Border Security
- Document Verification
- KYC
website: http://zamna.com
---
