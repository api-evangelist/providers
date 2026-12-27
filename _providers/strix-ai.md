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
    agent_card: conformant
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
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 140
  human_in_the_loop: 6
  name: Strix Agentic Access
  operation_count: 275
  slug: strix-ai-agentic-access
  summary_line: 275 operations · 140 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Aggregate dashboard analytics.
  name: Strix Analytics API
  slug: strix-ai-analytics-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Passive reconnaissance runs that map the organization's external attack surface, and the discovered-asset inventory they fill.
  name: Strix Asset Discovery API
  slug: strix-ai-asset-discovery-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Domains and repositories registered for scanning.
  name: Strix Assets API
  slug: strix-ai-assets-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: The Audit API from Strix — 1 operation(s) for audit.
  name: Strix Audit API
  slug: strix-ai-audit-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Credit balance, agent-payable top-ups, and automatic top-up settings.
  name: Strix Billing API
  slug: strix-ai-billing-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Conversational agent sessions.
  name: Strix Chat API
  slug: strix-ai-chat-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Device authorization endpoints that let the Strix CLI and coding agents sign in and receive an API token.
  name: Strix CLI API
  slug: strix-ai-cli-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Network connectors for scanning internal/private targets.
  name: Strix Connectors API
  slug: strix-ai-connectors-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Container registries, tracked images, image scans, findings, and SBOM components.
  name: Strix Containers API
  slug: strix-ai-containers-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: The Domains API from Strix — 2 operation(s) for domains.
  name: Strix Domains API
  slug: strix-ai-domains-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Third-party integrations (GitLab, Bitbucket, ticketing).
  name: Strix Integrations API
  slug: strix-ai-integrations-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: List and revoke organization invitations.
  name: Strix Invitations API
  slug: strix-ai-invitations-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: 'Organization knowledge base: documents, policies, and repo profiles that steer the agent.'
  name: Strix Knowledge API
  slug: strix-ai-knowledge-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Self-hosted license state, entitlements, and aggregate usage.
  name: Strix License API
  slug: strix-ai-license-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: The LLM API from Strix — 3 operation(s) for llm.
  name: Strix LLM API
  slug: strix-ai-llm-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Manage organization members and roles.
  name: Strix Members API
  slug: strix-ai-members-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Workspace configuration for the authenticated organization.
  name: Strix Organization API
  slug: strix-ai-organization-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Automated security review of pull requests.
  name: Strix PR Reviews API
  slug: strix-ai-pr-reviews-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: The Repositories API from Strix — 3 operation(s) for repositories.
  name: Strix Repositories API
  slug: strix-ai-repositories-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Persisted engine logs and the diagnostics bundle of a self-hosted install.
  name: Strix Run Logs API
  slug: strix-ai-run-logs-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Launch, monitor, and manage security scans.
  name: Strix Scans API
  slug: strix-ai-scans-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Recurring scan schedules (Pro plan).
  name: Strix Schedules API
  slug: strix-ai-schedules-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Search across issues, pentests, PR reviews, chats, assets and schedules.
  name: Strix Search API
  slug: strix-ai-search-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: SBOM inventory, supply-chain findings, scans, and policy for connected repositories.
  name: Strix Supply Chain API
  slug: strix-ai-supply-chain-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Per-domain test accounts (with optional MFA) the agent authenticates as during scans.
  name: Strix Test Users API
  slug: strix-ai-test-users-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Manage API tokens for authentication.
  name: Strix Tokens API
  slug: strix-ai-tokens-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Upload source/code/documentation archives for whitebox scans.
  name: Strix Uploads API
  slug: strix-ai-uploads-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: View and triage discovered vulnerabilities.
  name: Strix Vulnerabilities API
  slug: strix-ai-vulnerabilities-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: Configure webhook subscriptions for real-time event notifications.
  name: Strix Webhooks API
  slug: strix-ai-webhooks-api
- baseURL: https://docs.app.strix.ai/api/v1
  baseurl_source: declared
  description: List, create, and switch workspaces.
  name: Strix Workspaces API
  slug: strix-ai-workspaces-api
artifact_total: 48
asyncapis:
- description: ''
  name: Strix Ai Webhooks
  slug: strix-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/strix-ai/capabilities/strix-ai-capability-edges.yml
  title: Strix Business Capability Map
  type: CapabilityMap
  url: capabilities/strix-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/strix-ai/well-known/strix-ai-strix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strix-ai-strix-security.txt
- group: agent
  href: https://artifacts.apis.io/strix-ai/agentic-access/strix-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/strix-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/strix-ai/plans/strix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/strix-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/rules/strix-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/strix-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/json-ld/strix-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/strix-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/strix-ai/vocabulary/strix-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/strix-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/strix-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/asyncapi/strix-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/strix-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/data-model/strix-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strix-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/conventions/strix-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/strix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/conventions/strix-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strix-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/strix-ai/security/strix-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/strix-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strix-ai/authentication/strix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strix-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/errors/strix-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/strix-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/strix-ai/conformance/strix-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strix-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/strix-ai/llms/strix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strix-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/strix-ai/a2a/strix-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/strix-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/strix-ai/well-known/strix-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strix-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/strix-ai/well-known/strix-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/strix-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/strix-ai/well-known/strix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/strix-ai/hosts/strix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strix-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/strix-ai/vendors/strix-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strix-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.strix.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strix.ai/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.strix.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strix.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.strix.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usestrix
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.strix.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.strix.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strix.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strix.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.app.strix.ai\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strix.ai/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/strix-ai/security/strix-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strix-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/strix-ai/security/strix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strix.ai/
created: '2026-11-25'
description: Strix provides an AI‑powered penetration testing and autonomous security platform that continuously tests your code, APIs, cloud services and infrastructure, delivering validated findings with automatic fix pull‑requests. It aims to help development and security teams find and remediate vulnerabilities early, integrating into CI/CD pipelines and supporting a free starter tier for developers.
image: https://www.strix.ai/og.png
json_schemas:
- name: CreateScanRequest
  property_count: 23
  slug: strix-ai-create-scan-request
- name: LlmRequestEntry
  property_count: 34
  slug: strix-ai-llm-request-entry
- name: TicketingIntegrationSettings
  property_count: 25
  slug: strix-ai-ticketing-integration-settings
- name: TicketingIntegrationSettingsUpdate
  property_count: 18
  slug: strix-ai-ticketing-integration-settings-update
- name: UpdatePrReviewSettingsRequest
  property_count: 16
  slug: strix-ai-update-pr-review-settings-request
- name: UpdateScheduleRequest
  property_count: 26
  slug: strix-ai-update-schedule-request
jsonld:
- class_count: 120
  name: Strix Ai Context
  property_count: 394
  slug: strix-ai-context
layout: provider
modified: '2026-11-25'
name: Strix
nav: Providers
network: true
overview: 'Strix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Analytics API, Asset Discovery API, Assets API, and 27 more. Tagged areas include Artificial Intelligence, Security, Penetration Testing, DevOps, and Automation.


  The Strix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Strix''s developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 31 more developer resources.'
plans:
- name: Strix Plans Pricing
  plan_count: 1
  slug: strix-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Strix API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 12
  slug: strix-ai-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 54.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Strix Authentication
  slug: strix-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Strix Domain Security
  slug: strix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Strix Vulnerability Disclosure
  slug: strix-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: strix-ai-connect-bitbucket
  slug: strix-ai-connect-bitbucket
  url: https://artifacts.apis.io/strix-ai/skills/strix-ai-connect-bitbucket.md
- name: strix-ai-create-and-test-webhook
  slug: strix-ai-create-and-test-webhook
  url: https://artifacts.apis.io/strix-ai/skills/strix-ai-create-and-test-webhook.md
- name: strix-ai-create-connector-and-check-status
  slug: strix-ai-create-connector-and-check-status
  url: https://artifacts.apis.io/strix-ai/skills/strix-ai-create-connector-and-check-status.md
- name: strix-ai-manage-organization-members
  slug: strix-ai-manage-organization-members
  url: https://artifacts.apis.io/strix-ai/skills/strix-ai-manage-organization-members.md
slug: strix-ai
tags:
- Artificial Intelligence
- Security
- Penetration Testing
- DevOps
- Automation
website: https://strix.ai/
---
