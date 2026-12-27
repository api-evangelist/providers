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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Method Security Agentic Access
  operation_count: 23
  slug: method-security-agentic-access
  summary_line: 23 operations · 9 acting
api_count: 1
apis:
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The audit API from Method Security — 1 operation(s) for audit.
  name: Method Security Audit API
  phrasing_intents:
  - id: audit_getAuditEvents
    intent: Get audit events between two times
    question: What did my API gateway do between two timestamps?
  phrasing_ops: 1
  slug: method-security-audit-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The auth API from Method Security — 1 operation(s) for auth.
  name: Method Security Auth API
  phrasing_intents:
  - id: auth_getTokenWithClientCredentials
    intent: Get an access token with client credentials
    question: How do I get an access token for my client credentials?
  phrasing_ops: 1
  slug: method-security-auth-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The blueprints API from Method Security — 2 operation(s) for blueprints.
  name: Method Security Blueprints API
  phrasing_intents:
  - id: blueprints_listBlueprints
    intent: List Method blueprints
    question: Which Method blueprints are available and what parameters do they take?
  - id: blueprints_runBlueprint
    intent: Run a Method blueprint
    question: How do I run a Method blueprint in a specific environment?
  phrasing_ops: 2
  slug: method-security-blueprints-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The environments API from Method Security — 2 operation(s) for environments.
  name: Method Security Environments API
  phrasing_intents:
  - id: environments_getEnvironment
    intent: Get an environment by ID
    question: How do I look up an environment's details when I know its ID?
  - id: environments_getEnvironmentTagHierarchy
    intent: Get an environment's tag hierarchy
    question: What tag hierarchy paths contain a given environment?
  - id: environments_createEnvironment
    intent: Create an environment
    question: How do I create a new Method environment?
  - id: environments_uploadEnvironmentIntel
    intent: Upload intelligence to an environment
    question: How do I attach an intelligence file to an environment?
  - id: environments_searchEnvironments
    intent: Search environments
    question: Which environments match a tag filter?
  phrasing_ops: 5
  slug: method-security-environments-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The issues API from Method Security — 2 operation(s) for issues.
  name: Method Security Issues API
  phrasing_intents:
  - id: issues_getIssue
    intent: Get a method security issue
    question: How do I look up a single method security issue by ID?
  - id: updateIssue
    intent: Update a method security issue
    question: How do I change the severity of a method security issue?
  phrasing_ops: 2
  slug: method-security-issues-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The reports API from Method Security — 1 operation(s) for reports.
  name: Method Security Reports API
  phrasing_intents:
  - id: reports_getReport
    intent: Get a report as markdown
    question: How do I read a generated report document as markdown?
  phrasing_ops: 1
  slug: method-security-reports-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The signals API from Method Security — 1 operation(s) for signals.
  name: Method Security Signals API
  phrasing_intents:
  - id: signals_getSignalContentServer
    intent: Get the raw content of a signal
    question: How do I read the raw content behind a signal?
  phrasing_ops: 1
  slug: method-security-signals-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The skills API from Method Security — 3 operation(s) for skills.
  name: Method Security Skills API
  phrasing_intents:
  - id: skills_searchSkills
    intent: Search agent skills
    question: Which skills are available for agents to use?
  - id: skills_getSkill
    intent: Get a skill's content
    question: What does a particular skill contain?
  - id: skills_updateSkill
    intent: Update a skill
    question: How do I edit an existing skill's content?
  - id: skills_createSkill
    intent: Create a skill from markdown
    question: How do I add a new skill from markdown?
  phrasing_ops: 4
  slug: method-security-skills-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The system API from Method Security — 1 operation(s) for system.
  name: Method Security System API
  phrasing_intents:
  - id: system_getExternalIPAddresses
    intent: Get the Method platform's scan source IPs
    question: Which IP addresses do Method scans originate from?
  phrasing_ops: 1
  slug: method-security-system-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The targets API from Method Security — 3 operation(s) for targets.
  name: Method Security Targets API
  phrasing_intents:
  - id: targets_searchTargets
    intent: Search targeting runs (v2)
    question: How do I find targeting runs that match a filter?
  - id: targets_getTarget
    intent: Get a targeting run (v2)
    question: How do I look up a single targeting run by ID?
  - id: targets_getTargetReports
    intent: Get reports for a targeting run (v2)
    question: Where do I get the reports for a targeting run?
  - id: targets_getTargetFindings
    intent: Get finding IDs for a targeting run (v2)
    question: Which findings were found in a targeting run?
  - id: searchTargets
    intent: Search targeting runs (v1)
    question: How do I search targeting runs with the v1 API?
  - id: getTarget
    intent: Get a targeting run (v1)
    question: How do I fetch a targeting run by ID with the v1 API?
  - id: getTargetReports
    intent: Get reports for a targeting run (v1)
    question: Where do I get the reports for a targeting run with the v1 API?
  phrasing_ops: 7
  slug: method-security-targets-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The finding_definitions API from Method Security — 3 operation(s) for finding_definitions.
  name: Method Security Finding Definitions API
  phrasing_intents:
  - id: findingDefinitions_getFindingDefinition
    intent: Get a finding definition
    question: How do I look up a finding definition by ID?
  - id: findingDefinitions_searchFindingDefinitions
    intent: Search finding definitions
    question: How do I find finding definitions that match a filter?
  - id: findingDefinitions_updateFindingDefinitionSeverity
    intent: Change a finding definition's default severity
    question: How do I change the default severity of a finding definition?
  phrasing_ops: 3
  slug: method-security-finding-definitions-api
- baseURL: https://your-instance.method.delivery/method-api-gateway/api
  baseurl_source: declared
  description: The findings API from Method Security — 2 operation(s) for findings.
  name: Method Security Findings API
  phrasing_intents:
  - id: findings_getFinding
    intent: Get a security finding
    question: How do I look up one security finding by ID?
  - id: findings_updateFinding
    intent: Update a security finding
    question: How do I close a security finding with a reason?
  phrasing_ops: 2
  slug: method-security-findings-api
artifact_total: 34
asyncapis:
- description: ''
  name: Method Security Webhooks
  slug: method-security-webhooks
collections:
- collection_type: open
  name: API Reference audit API
  slug: open-method-security-audit-api
- collection_type: open
  name: API Reference audit auth API
  slug: open-method-security-auth-api
- collection_type: open
  name: API Reference audit blueprints API
  slug: open-method-security-blueprints-api
- collection_type: open
  name: API Reference audit environments API
  slug: open-method-security-environments-api
- collection_type: open
  name: API Reference audit issues API
  slug: open-method-security-issues-api
- collection_type: open
  name: API Reference audit reports API
  slug: open-method-security-reports-api
- collection_type: open
  name: API Reference audit signals API
  slug: open-method-security-signals-api
- collection_type: open
  name: API Reference audit skills API
  slug: open-method-security-skills-api
- collection_type: open
  name: API Reference audit system API
  slug: open-method-security-system-api
- collection_type: open
  name: API Reference audit targets API
  slug: open-method-security-targets-api
common:
- group: other
  href: https://artifacts.apis.io/method-security/capabilities/method-security-capability-edges.yml
  title: Method Security Business Capability Map
  type: CapabilityMap
  url: capabilities/method-security-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/method-security/overlays/method-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/method-security-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://method.security
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.method.security
- group: docs
  title: ''
  type: Documentation
  url: https://docs.method.security
- group: docs
  title: ''
  type: APIReference
  url: https://docs.method.security/developer/api-reference/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.method.security/guides/overview/get-started
- group: company
  title: ''
  type: Blog
  url: https://method.security/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/method-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://method.security/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://method.security/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/method-security/authentication/method-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/method-security-authentication.yml
- group: agent
  href: https://artifacts.apis.io/method-security/agentic-access/method-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/method-security-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/method-security/mcp/method-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/method-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/method-security/llms/method-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/method-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/method-security/well-known/method-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/method-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/method-security/well-known/method-security-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/method-security-api-catalog.json
- group: build
  href: https://artifacts.apis.io/method-security/packages/method-security-packages.yml
  title: ''
  type: Packages
  url: packages/method-security-packages.yml
- group: build
  href: https://artifacts.apis.io/method-security/packages/method-security-packages.yml
  title: ''
  type: SDKs
  url: packages/method-security-packages.yml
- group: build
  href: https://artifacts.apis.io/method-security/cli/method-security-cli.yml
  title: ''
  type: CLI
  url: cli/method-security-cli.yml
- group: design
  href: https://artifacts.apis.io/method-security/conventions/method-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/method-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/method-security/errors/method-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/method-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/method-security/lifecycle/method-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/method-security-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/method-security/changelog/method-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/method-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/method-security/data-model/method-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/method-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/method-security/conformance/method-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/method-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/method-security/asyncapi/method-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/method-security-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/method-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/method-security/security/method-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/method-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/method-security/security/method-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/method-security-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.method.security/platform/security-governance/reporting-security-concerns
- group: auth
  href: https://artifacts.apis.io/method-security/security/method-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/method-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/method-security/security/method-security-trust-center.yml
  title: ''
  type: Compliance
  url: security/method-security-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/method-security/terms/method-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/method-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/method-security/privacy/method-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/method-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/method-security/eligibility/method-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/method-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/method-security/data-license/method-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/method-security-data-license.yml
created: '2026-07-17'
description: 'Method Security is a cybersecurity company delivering cyber resilience to the U.S. Government and critical enterprises through an AI-native, full-spectrum security platform. The Method Platform blends offensive and defensive operations across cloud, on-premise, and internet-denied environments, and ships two flagship products: Bastion (digital-twin driven exposure and attack-surface management that maps, validates, and controls resources and attack paths) and Reaper/Operations (software-defined offensive operations and red-team execution). The platform is built around an Ontology object model, AI Agents governed by granular Policies, Jackal C2 agents, Overwatch terminal session recording, and an Explorer/Automator workspace. Method exposes a public REST API (OpenAPI 3.1) through the method-api-gateway, a published Python SDK (methodsdk), a docs MCP server, and OAuth 2.0 client-credentials authentication backed by Keycloak. Backed by OpenAI, Palantir, Andreessen Horowitz, General
  Catalyst, and Blackstone.'
image: https://www.method.security/content/seo/method-graphic-social-1200x628.png
layout: provider
mcp_servers:
- description: Method operates an official hosted MCP server for its documentation, advertised across the docs site and llms.txt for AI-client integration (Claude Code, Cursor, etc.). It exposes documentation search
  name: Method Security MCP Server
  slug: method-docs
modified: '2026-07-20'
name: Method Security
nav: Providers
network: true
overview: 'Method Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Audit API, Auth API, Blueprints API, and 9 more. Tagged areas include Company, Security, Cybersecurity, Offensive Security, and Exposure Management.


  The Method Security catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Method Security''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, CLI, changelog, and 30 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Method Security API Rules
  rule_count: 45
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 9
  slug: method-security-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.67
      facet: regulatory
      mean: 13.3
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/method-security/method-security-2026-08-07T172708.png
security:
- kind: authentication
  name: Method Security Authentication
  slug: method-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Method Security Domain Security
  slug: method-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Method Security Vulnerability Disclosure
  slug: method-security-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Method Security Trust Center
  slug: method-security-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: Manage agent skills
  slug: method-security-manage-agent-skills
  url: https://artifacts.apis.io/method-security/skills/method-security-manage-agent-skills.md
- name: Search and review targeting runs
  slug: method-security-review-targeting-runs
  url: https://artifacts.apis.io/method-security/skills/method-security-review-targeting-runs.md
- name: Create an environment and run a blueprint
  slug: method-security-run-a-blueprint
  url: https://artifacts.apis.io/method-security/skills/method-security-run-a-blueprint.md
- name: Triage and close a Method Issue
  slug: method-security-triage-and-close-issue
  url: https://artifacts.apis.io/method-security/skills/method-security-triage-and-close-issue.md
slug: method-security
tags:
- Company
- Security
- Cybersecurity
- Offensive Security
- Exposure Management
- Attack Surface Management
- Vulnerability Management
- Red Team
- AI Agents
- Government
website: https://method.security
---
