---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: Wattson Health Agentic Access
  operation_count: 67
  slug: wattson-health-agentic-access
  summary_line: 67 operations · 30 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: Actions are follow-up work during or after a run, such as sending a message or updating a connected app. Start by [listing a run's actions](#tag/runs/operation/runs_actions_list) and [reading an execu
  name: Wattson Health Actions API
  slug: wattson-health-actions-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: An automation defines inputs, outreach, completion and follow-up work. An enabled automation runs a published version when submitted or triggered. [Read the automation's inputs](#tag/automations/opera
  name: Wattson Health Automations API
  slug: wattson-health-automations-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: The capability catalog identifies actions and triggers offered by provider apps. [Find a component](#tag/capabilities/operation/capabilities_components_retrieve) and [read its fields and choices](#tag
  name: Wattson Health Capabilities API
  slug: wattson-health-capabilities-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A communication record identifies one call, AI text conversation, SMS or email, including a specific retry or a standalone inbound record. Find its ID in [dispatch history](#tag/runs/operation/runs_di
  name: Wattson Health Communication Records API
  slug: wattson-health-communication-records-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A configured capability combines a reusable action or trigger with its version, authorized account and property values. [Read the saved capability and its input contract](#tag/configured-capabilities/
  name: Wattson Health Configured Capabilities API
  slug: wattson-health-configured-capabilities-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A connection gives Tremi authorized access to a provider account. [List connections](#tag/connections/operation/connections_list) to reuse an account or [read a connection's status](#tag/connections/o
  name: Wattson Health Connections API
  slug: wattson-health-connections-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: '[Get your organization](#tag/organization/operation/organization_retrieve) to confirm the workspace, key scope and expiration. An expiration of null means no scheduled expiry. Append `/automations/{id'
  name: Wattson Health Organization API
  slug: wattson-health-organization-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: Pipedream Connect lets the account owner authorize a provider app for Tremi. [Create a sign-in link](#tag/pipedream/operation/pipedream_connect_token_create) and [check its session](#tag/pipedream/ope
  name: Wattson Health Pipedream API
  slug: wattson-health-pipedream-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A recipe is a published template for a new automation. [Read its version and slots](#tag/recipes/operation/strategy_recipe_retrieve), [preview the draft](#tag/recipes/operation/recipes_prepare_create)
  name: Wattson Health Recipes API
  slug: wattson-health-recipes-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A run group tracks runs admitted from one batch. [Read group progress](#tag/run-groups/operation/run_groups_retrieve), [look up the accepted rows](#tag/run-groups/operation/run_groups_rows_list) or [u
  name: Wattson Health Run Groups API
  slug: wattson-health-run-groups-api
- baseURL: https://app.tremi.ai
  baseurl_source: declared
  description: A run is one execution of an automation. [Find a run](#tag/runs/operation/runs_list) or use the ID from a submission receipt to [read progress](#tag/runs/operation/runs_retrieve), [read analysis](#tag
  name: Wattson Health Runs API
  slug: wattson-health-runs-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/wattson-health/agentic-access/wattson-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wattson-health-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/wattson-health/plans/wattson-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wattson-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/rules/wattson-health-rules.yml
  title: ''
  type: Spectral
  url: rules/wattson-health-rules.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/json-ld/wattson-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wattson-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/wattson-health/vocabulary/wattson-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wattson-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wattson-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/data-model/wattson-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wattson-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/conventions/wattson-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wattson-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/conventions/wattson-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wattson-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/lifecycle/wattson-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wattson-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/errors/wattson-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wattson-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wattson-health/conformance/wattson-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wattson-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/wattson-health/overlays/wattson-health-tremi-automation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wattson-health-tremi-automation-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wattson-health/llms/wattson-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattson-health-llms.txt
- group: build
  href: https://artifacts.apis.io/wattson-health/mcp/wattson-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wattson-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wattson-health/mcp/wattson-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wattson-health-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wattson-health/well-known/wattson-health-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wattson-health-www-security.txt
- group: agent
  href: https://artifacts.apis.io/wattson-health/well-known/wattson-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wattson-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/wattson-health/hosts/wattson-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wattson-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/wattson-health/integrations/wattson-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wattson-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wattson-health/vendors/wattson-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wattson-health-vendors.yml
- group: build
  href: https://artifacts.apis.io/wattson-health/packages/wattson-health-packages.yml
  title: ''
  type: SDKs
  url: packages/wattson-health-packages.yml
- group: build
  href: https://artifacts.apis.io/wattson-health/packages/wattson-health-packages.yml
  title: ''
  type: Packages
  url: packages/wattson-health-packages.yml
- group: auth
  href: https://artifacts.apis.io/wattson-health/authentication/wattson-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wattson-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.wattsonhealth.com
- group: auth
  href: https://artifacts.apis.io/wattson-health/security/wattson-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattson-health-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tremi.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tremi.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.tremi.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.tremi.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.tremi.ai
- group: auth
  title: ''
  type: Security
  url: https://www.tremi.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tremi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tremi.ai/privacy
created: '2026-12-24'
description: 'Wattson Health (Wattson, Inc.), a Y Combinator-backed company, built patient and pharmacy follow-up automation for healthcare providers and pharmacies. Its own domain, wattsonhealth.com, now redirects to a transition page stating "Wattson Health is now Tremi": existing Wattson Health credentials still open the customer workspace, and Tremi is described as "a Wattson, Inc. company". Under the Tremi brand the product calls and texts patients after missed visits to arrange scheduling callbacks, sends pharmacy pickup reminders, and routes replies and questions to staff.'
image: https://www.tremi.ai/tremi/social-2026-11-20.png
json_schemas:
- name: PublicActionExecution
  property_count: 15
  slug: wattson-health-public-action-execution
- name: PublicAutomationRun
  property_count: 23
  slug: wattson-health-public-automation-run
- name: PublicCommunicationRecord
  property_count: 14
  slug: wattson-health-public-communication-record
- name: PublicConfiguredCapabilityDetail
  property_count: 18
  slug: wattson-health-public-configured-capability-detail
- name: PublicConfiguredCapability
  property_count: 17
  slug: wattson-health-public-configured-capability
- name: PublicRunGroup
  property_count: 22
  slug: wattson-health-public-run-group
jsonld:
- class_count: 120
  name: Wattson Health Context
  property_count: 242
  slug: wattson-health-context
layout: provider
mcp_servers:
- description: Hosted MCP server for the Tremi Automation API (Wattson Health is now Tremi, a Wattson, Inc. company). The provider documents connecting an MCP client to https://app.tremi.ai/mcp over Streamable HTTP,
  name: Tremi MCP Server
  slug: tremi
modified: '2026-12-24'
name: Wattson Health
nav: Providers
network: true
overview: 'Wattson Health publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Actions API, Automations API, Capabilities API, and 8 more. Tagged areas include Company, Healthcare, Patient Engagement, Pharmacy, and Automation.


  The Wattson Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wattson Health''s developer surface includes authentication, pricing, engineering blog, signup flow, and 30 more developer resources.'
plans:
- name: Wattson Health Plans Pricing
  plan_count: 4
  slug: wattson-health-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Wattson Health Rate Limits
  slug: wattson-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Wattson Health API Rules
  rule_count: 63
  severity_counts:
    error: 50
    hint: 0
    info: 6
    warn: 7
  slug: wattson-health-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wattson Health Authentication
  slug: wattson-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wattson Health Domain Security
  slug: wattson-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: connect-a-provider
  slug: wattson-health-connect-a-provider
  url: https://artifacts.apis.io/wattson-health/skills/wattson-health-connect-a-provider.md
- name: monitor-and-review-a-batch
  slug: wattson-health-monitor-and-review-a-batch
  url: https://artifacts.apis.io/wattson-health/skills/wattson-health-monitor-and-review-a-batch.md
- name: publish-an-automation-draft
  slug: wattson-health-publish-an-automation-draft
  url: https://artifacts.apis.io/wattson-health/skills/wattson-health-publish-an-automation-draft.md
- name: start-an-automation-run
  slug: wattson-health-start-an-automation-run
  url: https://artifacts.apis.io/wattson-health/skills/wattson-health-start-an-automation-run.md
- name: submit-a-batch
  slug: wattson-health-submit-a-batch
  url: https://artifacts.apis.io/wattson-health/skills/wattson-health-submit-a-batch.md
slug: wattson-health
tags:
- Company
- Healthcare
- Patient Engagement
- Pharmacy
- Automation
- AI Voice
- SMS
- Y Combinator
website: https://www.wattsonhealth.com
---
