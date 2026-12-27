---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Compelling Agentic Access
  operation_count: 67
  slug: compelling-ai-agentic-access
  summary_line: 67 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Company records within a list, along with AI-generated insight columns.
  name: Compelling Accounts API
  slug: compelling-ai-accounts-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: People associated with accounts, along with AI-generated insight columns.
  name: Compelling Contacts API
  slug: compelling-ai-contacts-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: AI usage credits consumed by research and generation operations.
  name: Compelling Credits API
  slug: compelling-ai-credits-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Export list data to a file or push to a CRM / Google Sheets.
  name: Compelling Exports API
  slug: compelling-ai-exports-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: CRM and third-party integrations with field mapping configuration.
  name: Compelling Integrations API
  slug: compelling-ai-integrations-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Async job tracking for long-running operations like insight generation, contact discovery, and workflow runs.
  name: Compelling Jobs API
  slug: compelling-ai-jobs-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: A targeted list of accounts built from search or manual input.
  name: Compelling Lists API
  slug: compelling-ai-lists-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Cross-workspace account and contact discovery.
  name: Compelling Search API
  slug: compelling-ai-search-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Saved filter, column, and sort configurations on a list.
  name: Compelling Views API
  slug: compelling-ai-views-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Ordered research pipelines that run a series of enrichment steps against a list.
  name: Compelling Workflows API
  slug: compelling-ai-workflows-api
- baseURL: https://api.compelling.ai/v1
  baseurl_source: declared
  description: Top-level organizational unit. All resources belong to a workspace.
  name: Compelling Workspaces API
  slug: compelling-ai-workspaces-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/compelling-ai/capabilities/compelling-ai-capability-edges.yml
  title: Compelling Business Capability Map
  type: CapabilityMap
  url: capabilities/compelling-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/compelling-ai/agentic-access/compelling-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compelling-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/compelling-ai/plans/compelling-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compelling-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/rules/compelling-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/compelling-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/json-ld/compelling-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compelling-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/compelling-ai/vocabulary/compelling-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compelling-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compelling-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/data-model/compelling-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compelling-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/conventions/compelling-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compelling-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.compelling.ai/
- group: operate
  href: https://artifacts.apis.io/compelling-ai/lifecycle/compelling-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/compelling-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/lifecycle/compelling-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compelling-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/errors/compelling-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compelling-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compelling-ai/conformance/compelling-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compelling-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/compelling-ai/overlays/compelling-ai-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compelling-ai-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compelling-ai/llms/compelling-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compelling-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/compelling-ai/well-known/compelling-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compelling-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/compelling-ai/hosts/compelling-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compelling-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/compelling-ai/integrations/compelling-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compelling-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/compelling-ai/vendors/compelling-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compelling-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.compelling.ai/glossary/webhooks
- group: build
  title: ''
  type: SDKs
  url: https://www.compelling.ai/glossary/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://help.compelling.ai/category/4-getting-started
- group: auth
  href: https://artifacts.apis.io/compelling-ai/authentication/compelling-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compelling-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compelling-ai/security/compelling-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/compelling-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/compelling-ai/security/compelling-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compelling-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.compelling.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.compelling.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.compelling.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.compelling.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.compelling.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.compelling.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.compelling.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.compelling.ai/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.compelling.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compelling.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compelling.ai/legal/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/compelling-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@compellinghq
- group: other
  title: ''
  type: X
  url: https://x.com/compellingAi
- group: commercial
  href: https://artifacts.apis.io/compelling-ai/terms/compelling-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compelling-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compelling-ai/privacy/compelling-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compelling-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compelling-ai/eligibility/compelling-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compelling-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compelling-ai/ai-preferences/compelling-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compelling-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compelling-ai/data-license/compelling-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compelling-ai-data-license.yml
created: '2026-11-04'
description: Compelling (compelling.ai, operated by Seekwhens GmbH) is a Cologne, Germany based AI sales intelligence and contact enrichment platform. Its AI research agents build target account lists, enrich and score accounts and contacts, track user-defined buying signals and deliver source-backed insights into the CRM, with EU hosting and GDPR-native data. It publishes a Bearer-token REST API (https://api.compelling.ai/v1) covering workspaces, lists, accounts, contacts, workflows, exports, credits and integrations, and an MCP integration for Claude, ChatGPT and Gemini.
image: https://framerusercontent.com/images/24BOiNqyEKfPY1ACMTPE6zjwQ2o.png
json_schemas:
- name: Account
  property_count: 9
  slug: compelling-ai-account
- name: Contact
  property_count: 8
  slug: compelling-ai-contact
- name: CreditBalance
  property_count: 4
  slug: compelling-ai-credit-balance
- name: Export
  property_count: 6
  slug: compelling-ai-export
- name: FieldMappingInput
  property_count: 3
  slug: compelling-ai-field-mapping-input
- name: FieldMapping
  property_count: 4
  slug: compelling-ai-field-mapping
- name: Integration
  property_count: 3
  slug: compelling-ai-integration
- name: Job
  property_count: 8
  slug: compelling-ai-job
- name: List
  property_count: 8
  slug: compelling-ai-list
- name: PaginatedCreditTransactions
  property_count: 2
  slug: compelling-ai-paginated-credit-transactions
- name: View
  property_count: 7
  slug: compelling-ai-view
- name: Workflow
  property_count: 7
  slug: compelling-ai-workflow
- name: Workspace
  property_count: 3
  slug: compelling-ai-workspace
jsonld:
- class_count: 27
  name: Compelling Ai Context
  property_count: 56
  slug: compelling-ai-context
layout: provider
mcp_servers:
- description: 'Compelling''s official hosted remote MCP server. Per the provider''s MCP documentation it lets an AI assistant (Claude, Claude Code, ChatGPT, Gemini CLI) source companies and contacts, enrich them with '
  name: Compelling MCP
  slug: ai-compelling-mcp
modified: '2026-11-04'
name: Compelling
nav: Providers
network: true
overview: 'Compelling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Contacts API, Credits API, and 8 more. Tagged areas include Company, Sales Intelligence, Contact Enrichment, Artificial Intelligence, and CRM.


  The Compelling catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Compelling''s developer surface includes getting-started guide, authentication, documentation, API reference, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Compelling Plans Pricing
  plan_count: 5
  slug: compelling-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Compelling Rate Limits
  slug: compelling-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Compelling API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: compelling-ai-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.98
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Compelling Authentication
  slug: compelling-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Compelling Domain Security
  slug: compelling-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Compelling Trust Center
  slug: compelling-ai-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: build-a-target-account-list
  slug: compelling-ai-build-a-target-account-list
  url: https://artifacts.apis.io/compelling-ai/skills/compelling-ai-build-a-target-account-list.md
- name: enrich-accounts-with-insights
  slug: compelling-ai-enrich-accounts-with-insights
  url: https://artifacts.apis.io/compelling-ai/skills/compelling-ai-enrich-accounts-with-insights.md
- name: generate-contacts-and-export
  slug: compelling-ai-generate-contacts-and-export
  url: https://artifacts.apis.io/compelling-ai/skills/compelling-ai-generate-contacts-and-export.md
slug: compelling-ai
tags:
- Company
- Sales Intelligence
- Contact Enrichment
- Artificial Intelligence
- CRM
- Lead Generation
- GDPR
- MCP
website: https://www.compelling.ai/
---
