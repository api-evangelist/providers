---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Octolane Agentic Access
  operation_count: 37
  slug: octolane-ai-agentic-access
  summary_line: 37 operations · 24 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) that lets AI assistants search and update CRM records, notes and tasks, search emails and meetings, manage pipelines, read website visitor signals and query '
  name: Octolane MCP Server
  slug: octolane-mcp-server
- baseURL: https://api.octolane.com
  baseurl_source: declared
  description: Public endpoints for creating, bulk creating, listing, searching, and updating CRM data.
  name: Octolane CRM API
  slug: octolane-ai-crm-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/octolane-ai/agentic-access/octolane-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octolane-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/octolane-ai/rate-limits/octolane-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octolane-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octolane-ai/plans/octolane-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octolane-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/rules/octolane-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/octolane-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/json-ld/octolane-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/octolane-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/octolane-ai/vocabulary/octolane-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/octolane-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/octolane-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/data-model/octolane-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/octolane-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/octolane-ai/changelog/octolane-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/octolane-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/conventions/octolane-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/octolane-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/conventions/octolane-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/octolane-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.octolane.com/security
- group: auth
  href: https://artifacts.apis.io/octolane-ai/authentication/octolane-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octolane-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/octolane-ai/scopes/octolane-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/octolane-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/lifecycle/octolane-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/octolane-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/errors/octolane-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/octolane-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/octolane-ai/conformance/octolane-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octolane-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/octolane-ai/overlays/octolane-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/octolane-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/octolane-ai/llms/octolane-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octolane-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/octolane-ai/a2a/octolane-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/octolane-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/octolane-ai/mcp/octolane-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/octolane-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/octolane-ai/mcp/octolane-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/octolane-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/octolane-ai/well-known/octolane-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octolane-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/octolane-ai/hosts/octolane-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/octolane-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/octolane-ai/integrations/octolane-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/octolane-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/octolane-ai/vendors/octolane-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/octolane-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/octolane-ai/packages/octolane-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/octolane-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/octolane-ai/packages/octolane-ai-packages.yml
  title: ''
  type: Packages
  url: packages/octolane-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.octolane.com/security
- group: auth
  href: https://artifacts.apis.io/octolane-ai/security/octolane-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/octolane-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/octolane-ai/security/octolane-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/octolane-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/octolane-ai/security/octolane-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octolane-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.octolane.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.octolane.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.octolane.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.octolane.com/docs/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.octolane.com/docs/support/contact
- group: company
  title: ''
  type: Blog
  url: https://www.octolane.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/octolane-org
- group: commercial
  title: ''
  type: Pricing
  url: https://www.octolane.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.octolane.com/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.octolane.com/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.octolane.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.octolane.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.octolane.com/docs/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.octolane.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.octolane.com/subprocessor
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.octolane.com/privacy-policy
created: '2026-12-23'
description: Octolane (Octolane AI, Inc.) is a Y Combinator-backed self-driving AI CRM for teams and agents. Connected to Gmail, Google Calendar and recorded calls, it builds and updates accounts, contacts and deals on its own, finds deals, drafts follow-ups for approval and keeps a company brain (Knowledge). Developers and agents reach it through a public REST API at api.octolane.com (accounts, contacts, opportunities, notes, activities, pipelines, stages and custom fields, authenticated with a personal x-api-key) and a hosted remote MCP server at mcp.octolane.com/mcp with OAuth 2.0 or API-key auth; MCP, the REST API and webhooks are included on every plan.
image: https://www.octolane.com/assets/images/og-image-v6.jpg
json_schemas:
- name: AccountInput
  property_count: 21
  slug: octolane-ai-account-input
- name: BulkDeleteInput
  property_count: 0
  slug: octolane-ai-bulk-delete-input
- name: BulkUpdateInput
  property_count: 0
  slug: octolane-ai-bulk-update-input
- name: ContactInput
  property_count: 21
  slug: octolane-ai-contact-input
- name: OpportunityBulkCreateResult
  property_count: 4
  slug: octolane-ai-opportunity-bulk-create-result
- name: OpportunitySearchRequest
  property_count: 9
  slug: octolane-ai-opportunity-search-request
jsonld:
- class_count: 33
  name: Octolane Ai Context
  property_count: 113
  slug: octolane-ai-context
layout: provider
mcp_servers:
- description: Octolane's hosted MCP server lets external assistants read and update CRM records (accounts, contacts, deals, notes, tasks), search emails and meetings, manage pipelines and stages, read website visit
  name: Octolane MCP Server
  slug: octolane-mcp-server
modified: '2026-12-23'
name: Octolane
nav: Providers
network: true
overview: 'Octolane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including CRM API, and 1 more. Tagged areas include Company, CRM, Sales, Artificial Intelligence, and Agents.


  The Octolane catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Octolane''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 41 more developer resources.'
plans:
- name: Octolane Plans Pricing
  plan_count: 4
  slug: octolane-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Octolane Rate Limits
  slug: octolane-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Octolane API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: octolane-ai-rules
scopes:
- name: Octolane Scopes
  scope_count: 2
  slug: octolane-ai-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 72.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.7
      facet: regulatory
      mean: 15.1
      score: 53.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.05
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 84.4
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Octolane Authentication
  slug: octolane-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Octolane Domain Security
  slug: octolane-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Octolane Vulnerability Disclosure
  slug: octolane-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Octolane Trust Center
  slug: octolane-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 18
skills:
- name: account-brief
  slug: octolane-ai-account-brief
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-account-brief.md
- name: after-the-call
  slug: octolane-ai-after-the-call
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-after-the-call.md
- name: create-deal
  slug: octolane-ai-create-deal
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-create-deal.md
- name: deal-context
  slug: octolane-ai-deal-context
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-deal-context.md
- name: deals-gone-quiet
  slug: octolane-ai-deals-gone-quiet
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-deals-gone-quiet.md
- name: draft-follow-up-email
  slug: octolane-ai-draft-follow-up-email
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-draft-follow-up-email.md
- name: end-of-day
  slug: octolane-ai-end-of-day
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-end-of-day.md
- name: find-missing-deals
  slug: octolane-ai-find-missing-deals
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-find-missing-deals.md
- name: get-started
  slug: octolane-ai-get-started
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-get-started.md
- name: log-activity
  slug: octolane-ai-log-activity
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-log-activity.md
- name: my-tasks
  slug: octolane-ai-my-tasks
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-my-tasks.md
- name: pipeline-review
  slug: octolane-ai-pipeline-review
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-pipeline-review.md
- name: prepare-for-call
  slug: octolane-ai-prepare-for-call
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-prepare-for-call.md
- name: save-accounts-to-octolane
  slug: octolane-ai-save-accounts-to-octolane
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-save-accounts-to-octolane.md
- name: send-notetaker
  slug: octolane-ai-send-notetaker
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-send-notetaker.md
- name: octolane-ai-sync-crm-records-rest
  slug: octolane-ai-sync-crm-records-rest
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-sync-crm-records-rest.md
- name: teach-octolane
  slug: octolane-ai-teach-octolane
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-teach-octolane.md
- name: website-visitors-to-pipeline
  slug: octolane-ai-website-visitors-to-pipeline
  url: https://artifacts.apis.io/octolane-ai/skills/octolane-ai-website-visitors-to-pipeline.md
slug: octolane-ai
tags:
- Company
- CRM
- Sales
- Artificial Intelligence
- Agents
- MCP
- Pipeline Management
- Sales Automation
website: https://www.octolane.com
---
