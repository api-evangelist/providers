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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: coremodels-io Agentic Access
  operation_count: 8
  slug: coremodels-io-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: CoreModels' HTTP REST API (placeholder) – documented inside the product at https://go.coremodels.io.
  name: CoreModels API
  slug: coremodels-api
- baseURL: https://go.coremodels.io
  baseurl_source: declared
  description: The IntegrationApi API from coremodels-io — 7 operation(s) for integrationapi.
  name: coremodels-io Integration API
  phrasing_intents:
  - id: getV1ByProjectIdFetchNode
    intent: Get one node by project
    question: How do I fetch a single node by its ID in a project?
  - id: getV1ByProjectIdFetchNodes
    intent: List nodes by project
    question: How do I list all nodes of a given type in a project?
  - id: getV1ByProjectIdFetchImportProfiles
    intent: List import profiles by project
    question: What import profiles are configured for a project?
  - id: postV1ByProjectIdNode
    intent: Create a node by project
    question: How do I create a new node in a project?
  - id: putV1ByProjectIdNode
    intent: Replace a node by project
    question: How do I overwrite a node's properties in a project?
  - id: getV1ByProjectIdRestoreNodeById
    intent: Restore a deleted node by project
    question: How do I restore a node I deleted from a project?
  - id: deleteV1ByProjectIdNodeById
    intent: Delete a node by project
    question: How do I delete a node from a project?
  - id: postV1ByProjectIdRelation
    intent: Create a relation between nodes
    question: How do I link two nodes together in a project?
  phrasing_ops: 8
  slug: coremodels-io-integrationapi-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/coremodels-io/mcp/coremodels-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/coremodels-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coremodels-io/agentic-access/coremodels-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coremodels-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/coremodels-io/plans/coremodels-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coremodels-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coremodels-io/rules/coremodels-io-rules.yml
  title: ''
  type: Spectral
  url: rules/coremodels-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/coremodels-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coremodels-io/data-model/coremodels-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coremodels-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coremodels-io/changelog/coremodels-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coremodels-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coremodels-io/authentication/coremodels-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coremodels-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/coremodels-io/conformance/coremodels-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coremodels-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coremodels-io/llms/coremodels-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coremodels-io-llms.txt
- group: other
  href: https://artifacts.apis.io/coremodels-io/a2a/coremodels-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coremodels-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/coremodels-io/well-known/coremodels-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coremodels-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/coremodels-io/hosts/coremodels-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coremodels-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/coremodels-io/vendors/coremodels-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coremodels-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.coremodels.io/legal/security
- group: start
  title: ''
  type: Sandbox
  url: https://www.coremodels.io/playground
- group: start
  title: ''
  type: Login
  url: https://go.coremodels.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.coremodels.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.coremodels.io/recipe/airbyte/source-onboarding-review
- group: auth
  href: https://artifacts.apis.io/coremodels-io/security/coremodels-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coremodels-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coremodels.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coremodels.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coremodels.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coremodels.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coremodels.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coremodels.io/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coremodels
- group: commercial
  href: https://artifacts.apis.io/coremodels-io/terms/coremodels-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coremodels-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coremodels-io/privacy/coremodels-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coremodels-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coremodels-io/eligibility/coremodels-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coremodels-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coremodels-io/ai-preferences/coremodels-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coremodels-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coremodels-io/data-license/coremodels-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coremodels-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coremodels.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.coremodels.io/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://coremodels.io/openapi.json
  - status: null
    url: https://learn.coremodels.io/openapi.json
  - status: 401
    url: https://go.coremodels.io/mcp
  - status: 200
    url: https://coremodels.io/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: CoreModels provides a platform for importing, mapping, and exporting data schemas, enabling developers to build agents that understand and act on structured data. The service offers a low‑code environment for creating content models, integrates with various data sources, and exposes an MCP endpoint for agents to query. CoreModels aims to simplify data integration across applications, supporting schema versioning, transformation, and reuse.
finops:
- has_sources: true
  method: derived
  name: coremodels-io Finops
  primary_unit: subscription
  service_category: ''
  slug: coremodels-io-finops
  template: false
image: https://www.coremodels.io/favicon.ico
layout: provider
modified: '2026-10-29'
name: coremodels-io
nav: Providers
network: true
overview: 'coremodels-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Integration API, and 1 more. Tagged areas include Company, Data Modeling, API Platform, Integration, and Schema-Mapping.


  The coremodels-io catalog on APIs.io includes 1 Spectral governance ruleset.


  coremodels-io''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, pricing, and 28 more developer resources.'
plans:
- name: coremodels-io Plans Pricing
  plan_count: 3
  slug: coremodels-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: coremodels-io Rate Limits
  slug: coremodels-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: coremodels-io API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 1
  slug: coremodels-io-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.69
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 35.3
    developer_ergonomics: 55.1
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coremodels-io/coremodels-io-2026-11-03T125329.png
security:
- kind: authentication
  name: coremodels-io Authentication
  slug: coremodels-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: coremodels-io Domain Security
  slug: coremodels-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: create-node
  slug: coremodels-io-create-node
  url: https://artifacts.apis.io/coremodels-io/skills/coremodels-io-create-node.md
- name: fetch-node
  slug: coremodels-io-fetch-node
  url: https://artifacts.apis.io/coremodels-io/skills/coremodels-io-fetch-node.md
- name: fetch-nodes
  slug: coremodels-io-fetch-nodes
  url: https://artifacts.apis.io/coremodels-io/skills/coremodels-io-fetch-nodes.md
- name: update-node
  slug: coremodels-io-update-node
  url: https://artifacts.apis.io/coremodels-io/skills/coremodels-io-update-node.md
slug: coremodels-io
tags:
- Company
- Data Modeling
- API Platform
- Integration
- Schema-Mapping
website: https://coremodels.io/
---
