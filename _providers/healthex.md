---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: verified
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
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for patient outreach, consent checking and auditing, record-location search, test-patient creation, and usage reporting, plus a FHIR R4 server ($everything) for standards-based access to a co
  name: HealthEx API
  slug: healthex-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.healthex.io/press
- group: auth
  href: https://artifacts.apis.io/healthex/security/healthex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthex.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.healthex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.healthex.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.healthex.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.healthex.io/authentication
- group: operate
  title: ''
  type: Support
  url: https://support.healthex.io/kb
- group: start
  title: ''
  type: SignUp
  url: https://app.healthex.io/
- group: start
  title: ''
  type: Login
  url: https://app.healthex.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.healthex.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.healthex.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.healthex.io/
- group: auth
  href: https://artifacts.apis.io/healthex/authentication/healthex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/healthex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/healthex/scopes/healthex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/healthex-scopes.yml
- group: agent
  href: https://artifacts.apis.io/healthex/well-known/healthex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthex-well-known.yml
- group: agent
  href: https://artifacts.apis.io/healthex/mcp/healthex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/healthex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/healthex/llms/healthex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthex-llms.txt
- group: design
  href: https://artifacts.apis.io/healthex/conventions/healthex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/healthex-conventions.yml
- group: design
  href: https://artifacts.apis.io/healthex/errors/healthex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/healthex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/healthex/lifecycle/healthex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/healthex/lifecycle/healthex-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/healthex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/healthex/lifecycle/healthex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/healthex-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/healthex/changelog/healthex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/healthex-changelog.yml
- group: start
  href: https://artifacts.apis.io/healthex/sandbox/healthex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/healthex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/healthex/conformance/healthex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthex-conformance.yml
- group: design
  href: https://artifacts.apis.io/healthex/data-model/healthex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthex-data-model.yml
- group: agent
  href: https://artifacts.apis.io/healthex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/healthex/compliance/healthex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthex-compliance.yml
created: '2026-07-17'
description: HealthEx is a patient-centric health-data-rights platform that securely unifies an individual's medical records across places of care into one connected history, and lets them share that record — under explicit, patient-initiated consent — with providers, apps, and AI services. It operates as an Information Access Services (IAS) Provider on the TEFCA network, complies with HIPAA privacy rules, and reaches records across more than 80% of U.S. care providers. For developers HealthEx exposes a REST admin API (patient outreach, consent checking and auditing, record-location search, usage), a FHIR R4 server ($everything, USCDIv3), and a hosted Model Context Protocol server that gives AI agents governed, consent-scoped access to a patient's health record.
image: https://framerusercontent.com/assets/91Fl8WPMZvfgNsG45g8tmHf88w.png
layout: provider
mcp_servers:
- description: 'Hosted Model Context Protocol server exposing a consented patient''s FHIR-based health record to AI agents through standardized tools, with per-patient data isolation and natural-language search. Also '
  name: HealthEx MCP Server
  slug: healthex
modified: '2026-10-06'
name: HealthEx
nav: Providers
network: true
overview: 'HealthEx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Records, FHIR, and Patient Consent.


  HealthEx''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, authentication, and 22 more developer resources.'
random_paper: 11
scopes:
- name: HealthEx Scopes
  scope_count: 5
  slug: healthex-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 12.1
      score: 32.5
      weight: 0.15
    base: 31.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.9
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 34.9
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthex/healthex-2026-07-25T220838.png
security:
- kind: authentication
  name: HealthEx Authentication
  slug: healthex-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: HealthEx Domain Security
  slug: healthex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: HealthEx Trust Center
  slug: healthex-trust-center
  summary_line: HIPAA, TEFCA
skill_count: 3
skills:
- name: Add patients to a study and track record retrieval
  slug: healthex-add-patients-and-track-retrieval
  url: https://artifacts.apis.io/healthex/skills/healthex-add-patients-and-track-retrieval.md
- name: Check consent then fetch the full FHIR record
  slug: healthex-check-consent-and-fetch-fhir
  url: https://artifacts.apis.io/healthex/skills/healthex-check-consent-and-fetch-fhir.md
- name: Retrieve a patient's health summary via MCP
  slug: healthex-retrieve-patient-health-summary
  url: https://artifacts.apis.io/healthex/skills/healthex-retrieve-patient-health-summary.md
slug: healthex
tags:
- Company
- Healthcare
- Health Records
- FHIR
- Patient Consent
- Data Sharing
- Interoperability
- TEFCA
- MCP
- Agents
website: https://www.healthex.io/
---
