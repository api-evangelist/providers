---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Minicor Agentic Access
  operation_count: 7
  slug: minicor-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.laminar.run
  baseurl_source: declared
  description: The external API from Minicor — 7 operation(s) for external.
  name: Minicor External API
  phrasing_intents:
  - id: executeExternalFlow
    intent: Run a desktop automation workflow
    question: Can I trigger a desktop automation workflow from an external API key?
  - id: createConfigurationStoreExternal
    intent: Create a configuration store
    question: How do I create a new configuration store from an external API key?
  - id: deleteConfigurationStoreExternal
    intent: Archive a configuration store
    question: Can I archive a configuration store using an external API key?
  - id: restoreConfigurationStoreExternal
    intent: Restore an archived configuration store
    question: Can I bring back a configuration store I archived?
  - id: getConfigurationKeysExternal
    intent: List keys in a configuration store
    question: Which property keys are defined in a configuration store?
  - id: bulkUpdatePropertiesExternal
    intent: Update several properties in a config store
    question: Can I update many properties in a configuration store at once?
  - id: removePropertyExternal
    intent: Remove a property from a config store
    question: How do I delete one property from a configuration store?
  phrasing_ops: 7
  slug: minicor-external-api
artifact_total: 16
asyncapis:
- description: ''
  name: Minicor Webhooks
  slug: minicor-webhooks
collections:
- collection_type: postman
  name: Laminar Configuration Stores API
  slug: postman-minicor-configuration-stores-api
- collection_type: postman
  name: Laminar Configuration Stores external API
  slug: postman-minicor-external-api
- collection_type: postman
  name: Laminar Configuration Stores Workflows API
  slug: postman-minicor-workflows-api
- collection_type: open
  name: Laminar Configuration Stores API
  slug: open-minicor-configuration-stores-api
- collection_type: open
  name: Laminar Configuration Stores external API
  slug: open-minicor-external-api
- collection_type: open
  name: Laminar Configuration Stores Workflows API
  slug: open-minicor-workflows-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/minicor/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.laminar.run/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.laminar.run/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.laminar.run/api-guide/execute-a-workflow
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.laminar.run/getting-started
- group: auth
  href: https://artifacts.apis.io/minicor/authentication/minicor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minicor-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://minicor.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/laminar-run
- group: operate
  title: ''
  type: Support
  url: https://docs.laminar.run/get-in-touch/product-support
- group: start
  title: ''
  type: SignUp
  url: https://app.laminar.run/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.laminar.run/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.laminar.run/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.laminar.run/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.laminar.run/get-in-touch/changelog
- group: operate
  href: https://artifacts.apis.io/minicor/changelog/minicor-changelog.yml
  title: Minicor changelog (structured)
  type: ChangeLog
  url: changelog/minicor-changelog.yml
- group: design
  href: https://artifacts.apis.io/minicor/lifecycle/minicor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/minicor-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/minicor/mcp/minicor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minicor-mcp.yml
- group: build
  href: https://artifacts.apis.io/minicor/packages/minicor-packages.yml
  title: ''
  type: Packages
  url: packages/minicor-packages.yml
- group: build
  href: https://artifacts.apis.io/minicor/cli/minicor-cli.yml
  title: ''
  type: CLI
  url: cli/minicor-cli.yml
- group: agent
  href: https://artifacts.apis.io/minicor/llms/minicor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minicor-llms.txt
- group: agent
  href: https://artifacts.apis.io/minicor/well-known/minicor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minicor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/minicor/well-known/minicor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/minicor-security.txt
- group: auth
  href: https://artifacts.apis.io/minicor/security/minicor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/minicor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minicor/security/minicor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/minicor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/minicor/security/minicor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minicor-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.mycroft.io/trust/laminar
- group: auth
  title: ''
  type: Compliance
  url: https://app.mycroft.io/trust/laminar
- group: design
  href: https://artifacts.apis.io/minicor/conformance/minicor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minicor-conformance.yml
- group: design
  href: https://artifacts.apis.io/minicor/conventions/minicor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/minicor-conventions.yml
- group: design
  href: https://artifacts.apis.io/minicor/errors/minicor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/minicor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/minicor/data-model/minicor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minicor-data-model.yml
- group: other
  href: https://artifacts.apis.io/minicor/overlays/minicor-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/minicor-overlay.yaml
- group: design
  href: https://artifacts.apis.io/minicor/asyncapi/minicor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/minicor-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/minicor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/minicor/agentic-access/minicor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/minicor-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/minicor/terms/minicor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minicor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minicor/privacy/minicor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minicor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minicor/eligibility/minicor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minicor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/minicor/ai-preferences/minicor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/minicor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/minicor/data-license/minicor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minicor-data-license.yml
created: '2026-07-17'
description: 'Minicor (operated by Laminar Run, Inc.) is a platform for building and running desktop automations at scale using computer-use AI agents. Legacy desktop software such as EHRs, ERPs, DMS, WMS and PMS systems often has no API, so the only way to read or write data is to drive the desktop like a human. Minicor automates these systems reliably: install a desktop client on the machines running the legacy software, record a workflow, and trigger a full desktop workflow on a Windows VM with a single API call that returns structured JSON. Automations are stored as deterministic code for speed while a reasoning model, grounding model, reflection agent and OCR handle recovery, adaptation and edge cases, self-healing when UIs change. The developer-facing surface is the Laminar API (api.laminar.run) for executing workflows and managing configuration stores, authenticated with an API key. Minicor is SOC 2 Type II and HIPAA compliant and is a Y Combinator (X26) company.'
image: https://minicor.com/images/logo-minicor.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 7 tools listed.
  name: Minicor MCP Server
  slug: minicor
modified: '2026-07-20'
name: Minicor
nav: Providers
network: true
overview: 'Minicor publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: External API. Tagged areas include Company, Desktop Automation, RPA, Computer Use Agents, and Workflow Automation.


  The Minicor catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Minicor''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, signup flow, and 33 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Minicor API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: minicor-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.45
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 63.1
    developer_ergonomics: 68.0
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/minicor/minicor-2026-08-07T172954.png
security:
- kind: authentication
  name: Minicor Authentication
  slug: minicor-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Minicor Domain Security
  slug: minicor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Minicor Vulnerability Disclosure
  slug: minicor-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Minicor Trust Center
  slug: minicor-trust-center
  summary_line: SOC 2 Type II, HIPAA
skill_count: 1
skills:
- name: Execute a Minicor desktop-automation workflow
  slug: minicor-execute-workflow
  url: https://artifacts.apis.io/minicor/skills/minicor-execute-workflow.md
slug: minicor
tags:
- Company
- Desktop Automation
- RPA
- Computer Use Agents
- Workflow Automation
- Healthcare
- Legacy Systems
- AI Agents
- Integration
website: https://docs.laminar.run/
---
