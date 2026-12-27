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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Cognition Labs Agentic Access
  operation_count: 48
  slug: cognition-labs-agentic-access
  summary_line: 48 operations · 27 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Upload and download files for Devin to work with.
  name: Cognition Labs Attachments API
  phrasing_intents:
  - id: uploadAttachment
    intent: Upload a file for Devin to work with
    question: How do I upload a file so Devin can read it in a session?
  - id: downloadAttachment
    intent: Download an uploaded attachment
    question: Can I download a file I uploaded earlier?
  - id: postV1Attachments
    intent: Upload files for Devin (v1)
    question: Can I upload files for Devin using the v1 endpoint?
  - id: getV1AttachmentsByUuidByName
    intent: Download an attachment by UUID and name
    question: How do I download a file when I know its UUID and filename?
  phrasing_ops: 4
  slug: cognition-labs-attachments-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Agent Compute Unit (ACU) usage and billing metrics.
  name: Cognition Labs Consumption API
  phrasing_intents:
  - id: getEnterpriseDailyConsumption
    intent: Get daily ACU consumption for the enterprise
    question: How many ACUs has my enterprise used each day?
  - id: getSessionDailyConsumption
    intent: Get per-session daily ACU consumption
    question: How much ACU did each session use per day?
  phrasing_ops: 2
  slug: cognition-labs-consumption-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Cross-organization administration.
  name: Cognition Labs Enterprise (v3) API
  phrasing_intents:
  - id: listEnterpriseOrganizations
    intent: List organizations under my enterprise account
    question: Which organizations are under my enterprise account?
  - id: listEnterpriseAuditLogs
    intent: List enterprise audit log entries
    question: Who changed settings in my enterprise account recently?
  phrasing_ops: 2
  slug: cognition-labs-enterprise-v3-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Organization knowledge entries and folders.
  name: Cognition Labs Knowledge API
  phrasing_intents:
  - id: listKnowledge
    intent: List knowledge entries and folders
    question: What knowledge entries and folders do I have?
  - id: createKnowledge
    intent: Create a knowledge entry
    question: How do I add a new knowledge entry with a trigger description?
  - id: updateKnowledge
    intent: Update a knowledge entry
    question: How do I change the body or trigger of an existing knowledge entry?
  - id: deleteKnowledge
    intent: Delete a knowledge entry
    question: How do I delete a knowledge entry?
  - id: getV1Knowledge
    intent: List knowledge (v1)
    question: Which knowledge entries exist in my organization?
  - id: postV1Knowledge
    intent: Create a knowledge entry (v1)
    question: How do I create a knowledge entry through the v1 endpoint?
  - id: deleteV1KnowledgeByNoteId
    intent: Delete a knowledge entry (v1)
    question: How do I permanently delete a knowledge entry by ID?
  - id: putV1KnowledgeByNoteId
    intent: Update a knowledge entry (v1)
    question: How do I edit an existing knowledge entry with the v1 endpoint?
  phrasing_ops: 8
  slug: cognition-labs-knowledge-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Send and read messages within a running session.
  name: Cognition Labs Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a follow-up message to a Devin session
    question: How do I ask Devin a follow-up question in a running session?
  phrasing_ops: 1
  slug: cognition-labs-messages-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Current org-scoped session and user management.
  name: Cognition Labs Organizations (v3) API
  phrasing_intents:
  - id: createOrganizationSession
    intent: Start a Devin session in an organization
    question: How do I start a Devin session for my organization?
  - id: listOrganizationUsers
    intent: List users in an organization
    question: Who are the members of my organization?
  phrasing_ops: 2
  slug: cognition-labs-organizations-v3-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Reusable team playbooks that seed new sessions.
  name: Cognition Labs Playbooks API
  phrasing_intents:
  - id: listPlaybooks
    intent: List team playbooks (legacy)
    question: Which team playbooks exist in my Cognition Labs org?
  - id: createPlaybook
    intent: Create a team playbook (legacy)
    question: How do I create a new team playbook with the legacy endpoint?
  - id: getPlaybook
    intent: Get a team playbook (legacy)
    question: How do I read one team playbook with the legacy endpoint?
  - id: updatePlaybook
    intent: Update a team playbook (legacy)
    question: How do I edit an existing team playbook with the legacy endpoint?
  - id: deletePlaybook
    intent: Delete a team playbook (legacy)
    question: How do I delete a team playbook with the legacy endpoint?
  - id: getV1Playbooks
    intent: List team playbooks (v1)
    question: Which team playbooks can my organization access?
  - id: postV1Playbooks
    intent: Create a team playbook (v1)
    question: How do I create a team playbook through the v1 API?
  - id: getV1PlaybooksByPlaybookId
    intent: Get a team playbook (v1)
    question: How do I fetch a single team playbook through the v1 API?
  phrasing_ops: 10
  slug: cognition-labs-playbooks-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Encrypted credentials Devin can use inside sessions.
  name: Cognition Labs Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List all secrets (v2)
    question: Which secrets do we have stored in Cognition Labs?
  - id: createSecret
    intent: Create a secret (v2)
    question: How do I store a new API key as a secret?
  - id: deleteSecret
    intent: Delete a secret (v2)
    question: How do I permanently remove a secret?
  - id: getV1Secrets
    intent: List secrets metadata (v1)
    question: What secrets exist in the v1 API, without their values?
  - id: postV1Secrets
    intent: Create a secret (v1)
    question: How do I create a secret using the v1 API?
  - id: deleteV1SecretsBySecretId
    intent: Delete a secret (v1)
    question: How do I delete a secret with the v1 API?
  phrasing_ops: 6
  slug: cognition-labs-secrets-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Create and manage Devin sessions (v1 legacy surface).
  name: Cognition Labs Sessions API
  phrasing_intents:
  - id: createSession
    intent: Start a new Devin session
    question: How do I kick off a Devin session from a natural-language prompt?
  - id: listSessions
    intent: List Devin sessions (legacy)
    question: Which Devin sessions exist in my organization?
  - id: getSession
    intent: Get a session's status and output (legacy)
    question: What is the current status and message history of a legacy session?
  - id: terminateSession
    intent: Stop a running session (legacy)
    question: How do I stop a Devin session that is still running?
  - id: updateSessionTags
    intent: Replace a session's tags (legacy)
    question: How do I replace the tags on a legacy session?
  - id: getV1Sessions
    intent: List Devin sessions (v1)
    question: What Devin sessions exist in my organization, newest first?
  - id: postV1Sessions
    intent: Start a new Devin session (v1)
    question: How do I start a new Devin session through the v1 endpoint?
  - id: getV1SessionsBySessionId
    intent: Get a session's details (v1)
    question: What is the current status and timestamps of a v1 session?
  phrasing_ops: 11
  slug: cognition-labs-sessions-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Operations for enterprise-specific features and reporting
  name: Cognition Labs Enterprise API
  phrasing_intents:
  - id: getEnterpriseConsumption
    intent: Get enterprise consumption data
    question: How much has my enterprise organization consumed over a date range?
  phrasing_ops: 1
  slug: cognition-labs-enterprise-api
- baseURL: https://api.devin.ai/v1
  baseurl_source: declared
  description: Operations for managing audit logs
  name: Cognition Labs Audit Logs API
  phrasing_intents:
  - id: getV1AuditLogs
    intent: List audit logs
    question: Who changed settings in our organization recently?
  phrasing_ops: 1
  slug: cognition-labs-audit-logs-api
- description: DeepWiki is Cognition's AI-generated documentation for public GitHub repositories. Its free, remote, no-authentication MCP server at mcp.deepwiki.com exposes three tools - read_wiki_structure, read_wi
  name: DeepWiki MCP Server
  slug: cognition-labs-deepwiki-mcp
artifact_total: 50
collections:
- collection_type: open
  name: Devin API (Cognition Labs) Attachments API
  slug: open-cognition-labs-attachments-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Consumption API
  slug: open-cognition-labs-consumption-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Enterprise (v3) API
  slug: open-cognition-labs-enterprise-v3-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Knowledge API
  slug: open-cognition-labs-knowledge-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Messages API
  slug: open-cognition-labs-messages-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Organizations (v3) API
  slug: open-cognition-labs-organizations-v3-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Playbooks API
  slug: open-cognition-labs-playbooks-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Secrets API
  slug: open-cognition-labs-secrets-api
- collection_type: open
  name: Devin API (Cognition Labs) Attachments Sessions API
  slug: open-cognition-labs-sessions-api
- collection_type: open
  name: Devin API (Cognition Labs)
  slug: open-cognition-labs
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://old.cognition.ai/terms-of-service
- group: design
  href: https://artifacts.apis.io/cognition-labs/rules/cognition-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/cognition-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/cognition-labs/json-ld/cognition-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cognition-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/cognition-labs/vocabulary/cognition-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cognition-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cognition-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cognition-labs/data-model/cognition-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cognition-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/cognition-labs/cli/cognition-labs-cli.yml
  title: ''
  type: CLI
  url: cli/cognition-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/cognition-labs/changelog/cognition-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cognition-labs-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cognition.ai/
- group: design
  href: https://artifacts.apis.io/cognition-labs/errors/cognition-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cognition-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cognition-labs/conformance/cognition-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cognition-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cognition-labs/llms/cognition-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cognition-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/cognition-labs/a2a/cognition-labs-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cognition-labs-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cognition-labs/well-known/cognition-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cognition-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/cognition-labs/hosts/cognition-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognition-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cognition-labs/vendors/cognition-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognition-labs-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://cognition.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cognition.com/legal/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.devin.ai/tutorial-library/repo-setup
- group: docs
  title: ''
  type: APIReference
  url: https://docs.devin.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/cognition-labs/agentic-access/cognition-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cognition-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cognition-labs/security/cognition-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cognition-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cognition-labs/security/cognition-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cognition-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cognition-labs/security/cognition-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognition-labs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cognition-labs/authentication/cognition-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cognition-labs-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CognitionAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cognition-ai-labs
- group: company
  title: ''
  type: Website
  url: https://cognition.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.devin.ai
- group: commercial
  href: https://artifacts.apis.io/cognition-labs/plans/cognition-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cognition-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cognition-labs/rate-limits/cognition-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cognition-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cognition-labs/finops/cognition-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/cognition-labs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://cognition.com/blog
- group: other
  href: https://artifacts.apis.io/cognition-labs/capabilities/cognition-labs-capability-edges.yml
  title: Cognition Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/cognition-labs-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cognition-labs/terms/cognition-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cognition-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cognition-labs/privacy/cognition-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognition-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cognition-labs/eligibility/cognition-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cognition-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cognition-labs/ai-preferences/cognition-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cognition-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cognition-labs/data-license/cognition-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cognition-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognitionai/plugin-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cognitionai/devin-vuln-fixes
created: '2026-07-02'
description: Cognition Labs is the applied AI lab behind Devin, the autonomous AI software engineer that plans, writes, tests, and ships code inside its own shell, code editor, and browser. The Devin API lets teams create and drive Devin sessions programmatically - sending prompts and follow-up messages, attaching files, storing organizational knowledge and reusable playbooks, injecting secrets, and tracking Agent Compute Unit (ACU) consumption - across a legacy v1 surface, a v2 enterprise surface, and a current v3 organizations/enterprise surface built around service-user and personal access tokens.
finops:
- has_sources: true
  method: generated
  name: Cognition Labs Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: cognition-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cognition-labs.png
json_schemas:
- name: AuditLog
  property_count: 3
  slug: cognition-labs-audit-log
- name: CreateSessionInput
  property_count: 12
  slug: cognition-labs-create-session-input
- name: CreateSessionResponse
  property_count: 3
  slug: cognition-labs-create-session-response
- name: EnterpriseConsumptionResponse
  property_count: 2
  slug: cognition-labs-enterprise-consumption-response
- name: KnowledgeEntry
  property_count: 9
  slug: cognition-labs-knowledge-entry
- name: KnowledgeFolder
  property_count: 4
  slug: cognition-labs-knowledge-folder
- name: KnowledgeInput
  property_count: 6
  slug: cognition-labs-knowledge-input
- name: PlaybookInput
  property_count: 4
  slug: cognition-labs-playbook-input
- name: Playbook
  property_count: 11
  slug: cognition-labs-playbook
- name: SecretInput
  property_count: 5
  slug: cognition-labs-secret-input
- name: SecretMetadata
  property_count: 4
  slug: cognition-labs-secret-metadata
- name: SessionDetail
  property_count: 13
  slug: cognition-labs-session-detail
- name: SessionSummary
  property_count: 12
  slug: cognition-labs-session-summary
jsonld:
- class_count: 26
  name: Cognition Labs Context
  property_count: 68
  slug: cognition-labs-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.deepwiki.com over HTTP; 3 tools listed.
  name: DeepWiki
  slug: deepwiki
modified: '2026-07-02'
name: Cognition Labs
nav: Providers
network: true
overview: 'Cognition Labs publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Attachments API, Consumption API, Enterprise (v3) API, and 9 more. Tagged areas include Artificial Intelligence, AI Agents, Autonomous Coding, Software Engineering, and LLM.


  The Cognition Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cognition Labs'' developer surface includes CLI, changelog, getting-started guide, API reference, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Cognition Labs Plans Pricing
  plan_count: 6
  slug: cognition-labs-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Cognition Labs Rate Limits
  slug: cognition-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Cognition Labs API Rules
  rule_count: 67
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 9
  slug: cognition-labs-rules
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.37
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 54.1
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 18.2
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cognition-labs/cognition-labs-2026-07-25T210009.png
security:
- kind: authentication
  name: Cognition Labs Authentication
  slug: cognition-labs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cognition Labs Domain Security
  slug: cognition-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cognition Labs Vulnerability Disclosure
  slug: cognition-labs-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Cognition Labs Trust Center
  slug: cognition-labs-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: cognition-labs-create-use-terminate-session
  slug: cognition-labs-create-use-terminate-session
  url: https://artifacts.apis.io/cognition-labs/skills/cognition-labs-create-use-terminate-session.md
- name: cognition-labs-manage-knowledge
  slug: cognition-labs-manage-knowledge
  url: https://artifacts.apis.io/cognition-labs/skills/cognition-labs-manage-knowledge.md
- name: cognition-labs-manage-playbooks
  slug: cognition-labs-manage-playbooks
  url: https://artifacts.apis.io/cognition-labs/skills/cognition-labs-manage-playbooks.md
- name: cognition-labs-upload-download-attachment
  slug: cognition-labs-upload-download-attachment
  url: https://artifacts.apis.io/cognition-labs/skills/cognition-labs-upload-download-attachment.md
slug: cognition-labs
tags:
- Artificial Intelligence
- AI Agents
- Autonomous Coding
- Software Engineering
- LLM
- Devin
website: https://cognition.ai/
---
