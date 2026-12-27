---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Edgaze Agentic Access
  operation_count: 10
  slug: edgaze-ai-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.edgaze.ai/v1
  baseurl_source: declared
  description: Start runs and read their durable event log.
  name: Edgaze Runs API
  slug: edgaze-ai-runs-api
- baseURL: https://api.edgaze.ai/v1
  baseurl_source: declared
  description: Discover and inspect runnable workflows.
  name: Edgaze Workflows API
  slug: edgaze-ai-workflows-api
artifact_total: 18
asyncapis:
- description: ''
  name: Edgaze Ai Webhooks
  slug: edgaze-ai-webhooks
common:
- group: operate
  title: ''
  type: Support
  url: https://www.edgaze.ai/help
- group: agent
  href: https://artifacts.apis.io/edgaze-ai/agentic-access/edgaze-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edgaze-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/edgaze-ai/plans/edgaze-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgaze-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/rules/edgaze-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/edgaze-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/json-ld/edgaze-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edgaze-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/edgaze-ai/vocabulary/edgaze-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edgaze-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/edgaze-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/asyncapi/edgaze-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/edgaze-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/data-model/edgaze-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edgaze-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/edgaze-ai/changelog/edgaze-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/edgaze-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/conventions/edgaze-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/edgaze-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/conventions/edgaze-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edgaze-ai-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.edgaze.ai/docs/security-responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/authentication/edgaze-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edgaze-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/errors/edgaze-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edgaze-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edgaze-ai/conformance/edgaze-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgaze-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edgaze-ai/llms/edgaze-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgaze-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/well-known/edgaze-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgaze-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/well-known/edgaze-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgaze-ai-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/well-known/edgaze-ai-edgaze-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgaze-ai-edgaze-security.txt
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/well-known/edgaze-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/edgaze-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/edgaze-ai/well-known/edgaze-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgaze-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgaze-ai/hosts/edgaze-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edgaze-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgaze-ai/vendors/edgaze-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edgaze-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.edgaze.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.edgaze.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edgaze-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.edgaze.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/security/edgaze-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edgaze-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edgaze-ai/security/edgaze-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgaze-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgaze.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.edgaze.ai/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.edgaze.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.edgaze.ai/docs/api/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://www.edgaze.ai/docs/api/quickstart
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgaze.ai/docs/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgaze.ai/docs/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edgaze-ai/mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://edgaze.ai/openapi.json
  - status: null
    url: https://api.edgaze.ai/openapi.json
  - status: null
    url: https://mcp.edgaze.ai/openapi.json
  - status: null
    url: https://www.edgaze.ai/openapi.json
  - status: 401
    url: https://api.edgaze.ai/api/mcp
  - status: 401
    url: https://mcp.edgaze.ai/mcp
  reason: partner-login
  state: gated
created: '2026-11-06'
description: 'Run ready-made AI workflows on Edgaze: try a free demo with your own inputs, pay one price per run, or build and sell your own. No infrastructure to manage. Edgaze provides an AI workflow marketplace where developers can publish, sell, and run AI-powered automations without managing servers, offering a no‑code platform for creators and enterprises alike.'
image: https://www.edgaze.ai/og.png?v=4
json_schemas:
- name: CancelRunResponse
  property_count: 3
  slug: edgaze-ai-cancel-run-response
- name: CreateRunRequest
  property_count: 5
  slug: edgaze-ai-create-run-request
- name: RunEventsPage
  property_count: 4
  slug: edgaze-ai-run-events-page
- name: Run
  property_count: 13
  slug: edgaze-ai-run
- name: WorkflowDetail
  property_count: 24
  slug: edgaze-ai-workflow-detail
- name: WorkflowVersionsResponse
  property_count: 5
  slug: edgaze-ai-workflow-versions-response
jsonld:
- class_count: 40
  name: Edgaze Ai Context
  property_count: 94
  slug: edgaze-ai-context
layout: provider
modified: '2026-11-06'
name: Edgaze
nav: Providers
network: true
overview: 'Edgaze publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Runs API and Workflows API. Tagged areas include Marketplace, AI Workflows, Creator Program, Per‑run Pricing, and Workflow Studio.


  The Edgaze catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Edgaze''s developer surface includes support, changelog, authentication, pricing, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Edgaze Plans Pricing
  plan_count: 2
  slug: edgaze-ai-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Edgaze API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 5
  slug: edgaze-ai-rules
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edgaze-ai/edgaze-ai-2026-12-08T203238.png
security:
- kind: authentication
  name: Edgaze Authentication
  slug: edgaze-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Edgaze Domain Security
  slug: edgaze-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Edgaze Vulnerability Disclosure
  slug: edgaze-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: edgaze-ai-accept-workflow-update
  slug: edgaze-ai-accept-workflow-update
  url: https://artifacts.apis.io/edgaze-ai/skills/edgaze-ai-accept-workflow-update.md
- name: edgaze-ai-run-workflow
  slug: edgaze-ai-run-workflow
  url: https://artifacts.apis.io/edgaze-ai/skills/edgaze-ai-run-workflow.md
slug: edgaze-ai
tags:
- Marketplace
- AI Workflows
- Creator Program
- Per‑run Pricing
- Workflow Studio
website: https://edgaze.ai/
---
