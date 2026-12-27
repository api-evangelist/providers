---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 2
  name: Krobar.ai Agentic Access
  operation_count: 190
  slug: krobar-ai-agentic-access
  summary_line: 190 operations · 106 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: The Admin API from Krobar.ai — 1 operation(s) for admin.
  name: Krobar.ai Admin API
  slug: krobar-ai-admin-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: The Admin Plans API from Krobar.ai — 4 operation(s) for admin plans.
  name: Krobar.ai Admin Plans API
  slug: krobar-ai-admin-plans-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for managing file attachments
  name: Krobar.ai Attachments API
  slug: krobar-ai-attachments-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: '**IMPORTANT**: All endpoints in this API (except /health) require an API key in the `X-API-Key` header.'
  name: Krobar.ai Authentication API
  slug: krobar-ai-authentication-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for managing conversations and messages
  name: Krobar.ai Conversations API
  slug: krobar-ai-conversations-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for managing data sources for observed data
  name: Krobar.ai Data Sources API
  slug: krobar-ai-data-sources-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for working with probability distributions
  name: Krobar.ai Distributions API
  slug: krobar-ai-distributions-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for sending emails via SMTP
  name: Krobar.ai Email API
  slug: krobar-ai-email-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: The Formulas API from Krobar.ai — 1 operation(s) for formulas.
  name: Krobar.ai Formulas API
  slug: krobar-ai-formulas-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for creating and managing probabilistic graphs, including observed data for graph nodes and edges
  name: Krobar.ai Graphs API
  slug: krobar-ai-graphs-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Health check and system monitoring endpoints
  name: Krobar.ai Health API
  slug: krobar-ai-health-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for managing invite tokens that allow users to bypass the waitlist
  name: Krobar.ai Invite Tokens API
  slug: krobar-ai-invite-tokens-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for managing email newsletter subscriptions
  name: Krobar.ai Mailchimp API
  slug: krobar-ai-mailchimp-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Self-service endpoints for users
  name: Krobar.ai Me API
  slug: krobar-ai-me-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: The Plans API from Krobar.ai — 1 operation(s) for plans.
  name: Krobar.ai Plans API
  slug: krobar-ai-plans-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: The Policies API from Krobar.ai — 2 operation(s) for policies.
  name: Krobar.ai Policies API
  slug: krobar-ai-policies-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for organizing work into projects
  name: Krobar.ai Projects API
  slug: krobar-ai-projects-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for working with reusable task templates that can be cloned into projects or graphs
  name: Krobar.ai Task Templates API
  slug: krobar-ai-task-templates-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for team management and collaboration
  name: Krobar.ai Teams API
  slug: krobar-ai-teams-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for working with reusable graph templates that can be cloned into projects
  name: Krobar.ai Templates API
  slug: krobar-ai-templates-api
- baseURL: https://api.krobar.ai/v1
  baseurl_source: declared
  description: Endpoints for user administration and management
  name: Krobar.ai Users API
  slug: krobar-ai-users-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/krobar-ai/capabilities/krobar-ai-capability-edges.yml
  title: Krobar.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/krobar-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/krobar-ai/agentic-access/krobar-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/krobar-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/krobar-ai/plans/krobar-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krobar-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/rules/krobar-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/krobar-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/json-ld/krobar-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/krobar-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/krobar-ai/vocabulary/krobar-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/krobar-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/krobar-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/data-model/krobar-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/krobar-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/conventions/krobar-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/krobar-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/conventions/krobar-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/krobar-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/errors/krobar-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/krobar-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/krobar-ai/conformance/krobar-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/krobar-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/krobar-ai/llms/krobar-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krobar-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/krobar-ai/well-known/krobar-ai-fermi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krobar-ai-fermi-security.txt
- group: auth
  href: https://artifacts.apis.io/krobar-ai/well-known/krobar-ai-api-kromatic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krobar-ai-api-kromatic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/krobar-ai/well-known/krobar-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krobar-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/krobar-ai/hosts/krobar-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/krobar-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/krobar-ai/vendors/krobar-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/krobar-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/krobar-ai/authentication/krobar-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/krobar-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/krobar-ai/security/krobar-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krobar-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://krobar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://krobar.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.krobar.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://krobar.ai/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://krobar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krobar.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krobar.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://krobar.ai/contact-sales
created: '2026-11-14'
description: Krobar.ai provides AI-driven business forecasting and modeling tools that enable companies to create data‑backed financial forecasts without spreadsheets. Users describe an idea or project, and the platform runs Monte Carlo simulations to predict outcomes, risks, and confidence intervals. It offers integrations with popular services, customizable models, and enterprise‑grade security features, helping teams make informed decisions quickly.
image: https://krobar.ai/assets/krobar-share.png
json_schemas:
- name: GraphCreate
  property_count: 22
  slug: krobar-ai-graph-create
- name: GraphCreateWithProject
  property_count: 23
  slug: krobar-ai-graph-create-with-project
- name: GraphPatch
  property_count: 25
  slug: krobar-ai-graph-patch
- name: GraphResponse
  property_count: 39
  slug: krobar-ai-graph-response
- name: GraphUpdate
  property_count: 25
  slug: krobar-ai-graph-update
- name: SimulationSummaryResponse
  property_count: 14
  slug: krobar-ai-simulation-summary-response
jsonld:
- class_count: 120
  name: Krobar Ai Context
  property_count: 234
  slug: krobar-ai-context
layout: provider
modified: '2026-11-14'
name: Krobar.ai
nav: Providers
network: true
overview: 'Krobar.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Admin API, Admin Plans API, Attachments API, and 18 more. Tagged areas include Artificial Intelligence, Forecasting, Business, Analytics, and Modeling.


  The Krobar.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Krobar.ai''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Krobar.ai Plans Pricing
  plan_count: 3
  slug: krobar-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Krobar.ai API Rules
  rule_count: 54
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 15
  slug: krobar-ai-rules
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 46.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 34.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/krobar-ai/krobar-ai-2026-12-08T223503.png
security:
- kind: authentication
  name: Krobar.ai Authentication
  slug: krobar-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Krobar.ai Domain Security
  slug: krobar-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: krobar-ai-attachment-management
  slug: krobar-ai-attachment-management
  url: https://artifacts.apis.io/krobar-ai/skills/krobar-ai-attachment-management.md
- name: krobar-ai-create-and-retrieve-user
  slug: krobar-ai-create-and-retrieve-user
  url: https://artifacts.apis.io/krobar-ai/skills/krobar-ai-create-and-retrieve-user.md
- name: krobar-ai-create-team-and-add-member
  slug: krobar-ai-create-team-and-add-member
  url: https://artifacts.apis.io/krobar-ai/skills/krobar-ai-create-team-and-add-member.md
- name: krobar-ai-distribution-parameter-range
  slug: krobar-ai-distribution-parameter-range
  url: https://artifacts.apis.io/krobar-ai/skills/krobar-ai-distribution-parameter-range.md
slug: krobar-ai
tags:
- Artificial Intelligence
- Forecasting
- Business
- Analytics
- Modeling
website: https://krobar.ai/
---
