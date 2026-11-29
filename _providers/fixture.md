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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete company records.
  name: Fixture Accounts API
  slug: fixture-accounts-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List and ingest CRM Activity records.
  name: Fixture Activities API
  slug: fixture-activities-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete person records.
  name: Fixture Contacts API
  slug: fixture-contacts-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete Deal records.
  name: Fixture Deals API
  slug: fixture-deals-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Fixture API API from Fixture — 1 operation(s) for fixture api.
  name: Fixture API
  slug: fixture-fixture-api-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and convert Leads.
  name: Fixture Leads API
  slug: fixture-leads-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create Notes linked to CRM entities.
  name: Fixture Notes API
  slug: fixture-notes-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List Pipelines and inspect their nested stages.
  name: Fixture Pipelines API
  slug: fixture-pipelines-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: List Task status definitions available to the current organization.
  name: Fixture Task Statuses API
  slug: fixture-task-statuses-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Create, read, update, and delete Tasks.
  name: Fixture Tasks API
  slug: fixture-tasks-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Users API from Fixture — 1 operation(s) for users.
  name: Fixture Users API
  slug: fixture-users-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Fixture — 8 operation(s) for custom fields.
  name: Fixture Custom Fields API
  slug: fixture-custom-fields-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: The Lead Lists API from Fixture — 3 operation(s) for lead lists.
  name: Fixture Lead Lists API
  slug: fixture-lead-lists-api
- baseURL: https://beta-api.fixture.app/api/v1
  baseurl_source: declared
  description: Describe and synchronously query authorized Semantic Query datasets.
  name: Fixture Reporting API
  slug: fixture-reporting-api
artifact_total: 35
collections:
- collection_type: open
  name: Fixture Accounts API
  slug: open-fixture-accounts-api
- collection_type: open
  name: Fixture Accounts Activities API
  slug: open-fixture-activities-api
- collection_type: open
  name: Fixture Accounts Contacts API
  slug: open-fixture-contacts-api
- collection_type: open
  name: Fixture Accounts Deals API
  slug: open-fixture-deals-api
- collection_type: open
  name: Fixture Accounts Fixture API API
  slug: open-fixture-fixture-api-api
- collection_type: open
  name: Fixture Accounts Leads API
  slug: open-fixture-leads-api
- collection_type: open
  name: Fixture Accounts Notes API
  slug: open-fixture-notes-api
- collection_type: open
  name: Fixture Accounts Pipelines API
  slug: open-fixture-pipelines-api
- collection_type: open
  name: Fixture Accounts Task Statuses API
  slug: open-fixture-task-statuses-api
- collection_type: open
  name: Fixture Accounts Tasks API
  slug: open-fixture-tasks-api
- collection_type: open
  name: Fixture Accounts Users API
  slug: open-fixture-users-api
common:
- group: other
  href: https://artifacts.apis.io/fixture/capabilities/fixture-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fixture-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fixture/overlays/fixture-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fixture-v1-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/fixture/security/fixture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixture.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fixture.app/docs
- group: docs
  title: ''
  type: Documentation
  url: https://fixture.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fixture.app/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://fixture.app/docs/getting-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://beta.fixture.app
- group: start
  title: ''
  type: SignUp
  url: https://fixture.app/beta
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fixture.app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixture.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixture.app/privacy
- group: operate
  title: ''
  type: RateLimits
  url: https://fixture.app/docs/api-reference/rate-limiting
- group: design
  title: ''
  type: ErrorCodes
  url: https://fixture.app/docs/api-reference/errors
- group: design
  href: https://artifacts.apis.io/fixture/conventions/fixture-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fixture-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixture/conventions/fixture-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fixture-conventions.yml
- group: design
  href: https://artifacts.apis.io/fixture/errors/fixture-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fixture-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fixture/lifecycle/fixture-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fixture-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fixture/authentication/fixture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fixture-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fixture/scopes/fixture-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fixture-scopes.yml
- group: agent
  href: https://artifacts.apis.io/fixture/mcp/fixture-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fixture-mcp.yml
- group: build
  href: https://artifacts.apis.io/fixture/cli/fixture-cli.yml
  title: ''
  type: CLI
  url: cli/fixture-cli.yml
- group: design
  href: https://artifacts.apis.io/fixture/data-model/fixture-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fixture-data-model.yml
- group: design
  href: https://artifacts.apis.io/fixture/conformance/fixture-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fixture-conformance.yml
- group: build
  href: https://artifacts.apis.io/fixture/packages/fixture-packages.yml
  title: ''
  type: Packages
  url: packages/fixture-packages.yml
- group: agent
  href: https://artifacts.apis.io/fixture/well-known/fixture-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixture-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fixture/llms/fixture-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixture-llms.txt
- group: agent
  href: https://artifacts.apis.io/fixture/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fixture/terms/fixture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fixture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fixture/privacy/fixture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fixture-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fixture/eligibility/fixture-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fixture-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fixture/ai-preferences/fixture-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fixture-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fixture/data-license/fixture-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fixture-data-license.yml
created: '2026-07-17'
description: Fixture is an AI-native CRM built for startups, backed by Y Combinator (Winter 2026 batch). Fixture aggregates every customer interaction — email, calendar, Slack and Slack Connect, meeting notes from Granola, Notion and Circleback, and Stripe billing events — into a single structured activity graph across Accounts, Contacts, Deals, Leads, Tasks and Notes, then uses agents to surface next actions and keep records current without manual data entry. The whole system is programmable — Fixture publishes a documented REST v1 API with a generated OpenAPI 3.1 description, a hosted remote MCP server with OAuth 2.1 and dynamic client registration, and a first-party agent-oriented CLI, so humans and agents work against the same surface.
image: https://fixture.app/logo-for-black.svg
layout: provider
mcp_servers:
- description: Remote MCP server at beta-api.fixture.app over HTTP.
  name: Fixture MCP
  slug: fixture-mcp
modified: '2026-09-16'
name: Fixture
nav: Providers
network: true
overview: 'Fixture publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Activities API, Contacts API, and 11 more. Tagged areas include Company, CRM, Sales, B2B, and Artificial Intelligence.


  The Fixture catalog on APIs.io includes 1 Spectral governance ruleset.


  Fixture''s developer surface includes documentation, API reference, getting-started guide, signup flow, authentication, CLI, and 28 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Fixture API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 7
  slug: fixture-rules
scopes:
- name: Fixture Scopes
  scope_count: 0
  slug: fixture-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 49.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.93
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 70.5
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 52.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/fixture/fixture-2026-07-25T214655.png
security:
- kind: authentication
  name: Fixture Authentication
  slug: fixture-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Fixture Domain Security
  slug: fixture-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: fixture-contact-sync-with-merge-handling
  slug: fixture-contact-sync-with-merge-handling
- name: fixture-deal-pipeline-management
  slug: fixture-deal-pipeline-management
- name: fixture-idempotent-activity-ingestion
  slug: fixture-idempotent-activity-ingestion
- name: fixture-lead-intake-and-conversion
  slug: fixture-lead-intake-and-conversion
- name: fixture-task-triage
  slug: fixture-task-triage
slug: fixture
tags:
- Company
- CRM
- Sales
- B2B
- Artificial Intelligence
- Agents
- MCP
website: https://fixture.app
---
