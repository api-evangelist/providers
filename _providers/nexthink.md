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
  band: agent-aware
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Nexthink Agentic Access
  operation_count: 17
  slug: nexthink-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 7
apis:
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Campaigns API from Nexthink — 1 operation(s) for campaigns.
  name: Nexthink Campaigns API
  phrasing_intents:
  - id: triggerCampaign
    intent: Send a campaign to users
    question: How do I push a campaign to specific users?
  phrasing_ops: 1
  slug: nexthink-campaigns-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The device-deletions API from Nexthink — 1 operation(s) for device-deletions.
  name: Nexthink Device Deletions API
  phrasing_intents:
  - id: deleteDevices
    intent: Schedule devices for deletion from inventory
    question: How do I remove devices from the Nexthink inventory?
  phrasing_ops: 1
  slug: nexthink-device-deletions-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The enrichment API from Nexthink — 1 operation(s) for enrichment.
  name: Nexthink Enrichment API
  phrasing_intents:
  - id: enrichmentDataFields
    intent: Enrich custom, virtualization or organization fields
    question: Can I enrich custom fields on any object?
  phrasing_ops: 1
  slug: nexthink-enrichment-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Execute API from Nexthink — 2 operation(s) for execute.
  name: Nexthink Execute API
  phrasing_intents:
  - id: execute
    intent: Run an NQL V1 query
    question: How do I run a saved NQL query with NQL V1?
  - id: postApiV2NqlExecute
    intent: Run an NQL V2 query
    question: How do I run a saved NQL query with NQL V2?
  phrasing_ops: 2
  slug: nexthink-execute-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Export API from Nexthink — 2 operation(s) for export.
  name: Nexthink Export API
  phrasing_intents:
  - id: export-get
    intent: Start an NQL export
    question: How do I export the results of an NQL query to a file?
  - id: export-post
    intent: Run an NQL export from a request body
    question: Can I post an NQL query to export its results?
  - id: status
    intent: Check an NQL export's status
    question: Has my NQL export finished?
  phrasing_ops: 3
  slug: nexthink-export-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Handoff API API from Nexthink — 1 operation(s) for handoff api.
  name: Nexthink Handoff API
  phrasing_intents:
  - id: handleHandoffRequest
    intent: Hand off a message to Spark
    question: How do I send a user's message to Spark for a Teams reply?
  phrasing_ops: 1
  slug: nexthink-handoff-api-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Remote actions API from Nexthink — 3 operation(s) for remote actions.
  name: Nexthink Remote actions API
  phrasing_intents:
  - id: executeRA
    intent: Trigger a remote action on devices
    question: How do I run a remote action on a set of devices?
  - id: getAllRemoteActions
    intent: List remote actions
    question: Which remote actions are configured in Nexthink?
  - id: getRemoteActionByNqlId
    intent: Get a remote action's configuration
    question: How do I see the configuration of one remote action?
  phrasing_ops: 3
  slug: nexthink-remote-actions-api
- baseURL: https://instance.api.us.nexthink.cloud
  baseurl_source: declared
  description: The Workflows API from Nexthink — 5 operation(s) for workflows.
  name: Nexthink Workflows API
  phrasing_intents:
  - id: executeEA
    intent: Trigger a workflow by device or user
    question: How do I run a workflow on a list of devices?
  - id: executeEAWithExternalIds
    intent: Trigger a workflow by external user or device IDs
    question: Can I trigger a workflow using a user's email address instead of a security ID?
  - id: triggerThinklet
    intent: Resume a waiting workflow execution
    question: How do I resume a workflow execution that is waiting for an event?
  - id: getAllWorkflows
    intent: List workflows by dependency and trigger
    question: Which workflows depend on a given dependency and use a specific trigger?
  - id: getWorkflow
    intent: Get a workflow's configuration
    question: How do I see the configuration of one workflow by its NQL ID?
  phrasing_ops: 5
  slug: nexthink-workflows-api
artifact_total: 27
collections:
- collection_type: open
  name: Campaigns API
  slug: open-nexthink-campaigns-api
- collection_type: open
  name: Campaigns device-deletions API
  slug: open-nexthink-device-deletions-api
- collection_type: open
  name: Campaigns enrichment API
  slug: open-nexthink-enrichment-api
- collection_type: open
  name: Campaigns Execute API
  slug: open-nexthink-execute-api
- collection_type: open
  name: Campaigns Export API
  slug: open-nexthink-export-api
- collection_type: open
  name: Campaigns Handoff API API
  slug: open-nexthink-handoff-api-api
- collection_type: open
  name: Campaigns Remote actions API
  slug: open-nexthink-remote-actions-api
- collection_type: open
  name: Campaigns Workflows API
  slug: open-nexthink-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/nexthink/capabilities/nexthink-capability-edges.yml
  title: Nexthink Business Capability Map
  type: CapabilityMap
  url: capabilities/nexthink-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nexthink/overlays/nexthink-campaigns-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexthink-campaigns-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nexthink.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexthink.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexthink.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexthink.com/api/api-credentials
- group: auth
  href: https://artifacts.apis.io/nexthink/authentication/nexthink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexthink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nexthink/scopes/nexthink-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nexthink-scopes.yml
- group: design
  href: https://artifacts.apis.io/nexthink/conventions/nexthink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexthink-conventions.yml
- group: design
  href: https://artifacts.apis.io/nexthink/errors/nexthink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexthink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexthink/lifecycle/nexthink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexthink-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nexthink/changelog/nexthink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexthink-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nexthink.com/platform/whats-new
- group: design
  href: https://artifacts.apis.io/nexthink/data-model/nexthink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexthink-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexthink/conformance/nexthink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexthink-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nexthink.com/trust-center
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.nexthink.com/trust-center
- group: agent
  href: https://artifacts.apis.io/nexthink/mcp/nexthink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nexthink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexthink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nexthink/agentic-access/nexthink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexthink-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/nexthink/llms/nexthink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexthink-llms.txt
- group: agent
  href: https://artifacts.apis.io/nexthink/well-known/nexthink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexthink-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nexthink/well-known/nexthink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexthink-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.nexthink.com/responsible-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/nexthink/security/nexthink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexthink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nexthink/security/nexthink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexthink-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.nexthink.com/blog
- group: operate
  title: ''
  type: Support
  url: https://community.nexthink.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nexthink
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexthink.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.nexthink.com/legal/services-terms
- group: company
  title: ''
  type: Website
  url: https://www.nexthink.com
- group: other
  href: https://artifacts.apis.io/nexthink/privacy/nexthink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexthink-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexthink/eligibility/nexthink-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexthink-eligibility.yml
created: '2026-07-17'
description: Nexthink is a digital employee experience (DEX) management company. Its Infinity platform combines real-time endpoint analytics, employee sentiment, and automated remediation so IT teams can proactively detect and fix issues across every device. Nexthink exposes a set of OAuth 2.0-secured public APIs — NQL (query), Remote Actions, Workflows, Enrichment, Campaigns, Data Management, and Spark — that let external tools pull DEX data and drive endpoint automation. Backed by Index Ventures; added to the API Evangelist network and enriched from Nexthink's published developer documentation.
image: https://www.nexthink.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: Nexthink
nav: Providers
network: true
overview: 'Nexthink publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Campaigns API, Device Deletions API, Enrichment API, and 5 more. Tagged areas include Company, Business Applications, Digital Employee Experience, Endpoint Analytics, and IT Operations.


  The Nexthink catalog on APIs.io includes 1 Spectral governance ruleset.


  Nexthink''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 27 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Nexthink API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 4
  slug: nexthink-rules
scopes:
- name: Nexthink Scopes
  scope_count: 1
  slug: nexthink-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.67
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nexthink/nexthink-2026-08-07T185209.png
security:
- kind: authentication
  name: Nexthink Authentication
  slug: nexthink-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Nexthink Domain Security
  slug: nexthink-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nexthink Vulnerability Disclosure
  slug: nexthink-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Nexthink Trust Center
  slug: nexthink-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Enrich Nexthink inventory objects
  slug: nexthink-enrich-inventory
  url: https://artifacts.apis.io/nexthink/skills/nexthink-enrich-inventory.md
- name: Run a Nexthink NQL query
  slug: nexthink-run-nql-query
  url: https://artifacts.apis.io/nexthink/skills/nexthink-run-nql-query.md
- name: Trigger a Nexthink remote action
  slug: nexthink-trigger-remote-action
  url: https://artifacts.apis.io/nexthink/skills/nexthink-trigger-remote-action.md
- name: Trigger a Nexthink workflow
  slug: nexthink-trigger-workflow
  url: https://artifacts.apis.io/nexthink/skills/nexthink-trigger-workflow.md
slug: nexthink
tags:
- Company
- Business Applications
- Digital Employee Experience
- Endpoint Analytics
- IT Operations
- Automation
- Observability
website: https://www.nexthink.com
---
