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
    agent_card: false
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
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 61.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 1
  name: Parley Agentic Access
  operation_count: 89
  slug: parley-agentic-access
  summary_line: 89 operations · 49 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that offers the same Parley workspace data as the REST API through a smaller set of tools, for Claude, ChatGPT, Claude Code and Codex. Clients sign in with a Parley a
  name: Parley MCP Server
  slug: parley-mcp
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: An account is a client organization. Contacts belong to it, and projects link to it.
  name: Parley Accounts API
  slug: parley-accounts-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'What happened across the organization or on one record: changes, links, notes, files, USCIS case updates, and synced emails and meetings. Each item''s kind says which details it carries.'
  name: Parley Activity API
  slug: parley-activity-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Instructions Parley's assistant carries out on a schedule or when something happens in Parley or Slack, as the person who created them, with nobody present.
  name: Parley Automations API
  slug: parley-automations-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: A contact is a person, optionally belonging to one account and linked to projects.
  name: Parley Contacts API
  slug: parley-contacts-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Custom fields defined for projects, accounts, contacts, or tasks. Records carry their values in fields, keyed by field name.
  name: Parley Fields API
  slug: parley-fields-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Files and folders of a project, account, contact, or shared space, or the organization's Library. Add a file by creating an upload, PUTting its bytes, and adding the upload to a location.
  name: Parley Files API
  slug: parley-files-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Markdown notes on a project, account, or contact. Updates take the version you last read, so concurrent edits fail with 409 VERSION_CONFLICT instead of overwriting.
  name: Parley Notes API
  slug: parley-notes-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'A project is a matter or case: it groups the files, notes, activity, and tasks for one engagement, and links to the accounts and contacts it involves.'
  name: Parley Projects API
  slug: parley-projects-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'Custom relationships the firm defines between projects, accounts, contacts, shared spaces, and team members, such as a project''s Sponsoring entity, and the links between records under them, each with '
  name: Parley Relationships API
  slug: parley-relationships-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Conversations with Parley's assistant, from the web app, Word, Outlook, automation runs, and the API. Start one with a message, follow up or steer it while it works, and read its replies.
  name: Parley Sessions API
  slug: parley-sessions-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'A shared space is where the firm collects what it needs from one or more contacts, who each open it through their own link: requests, today questionnaires to answer, and folders to add documents to. I'
  name: Parley Shared spaces API
  slug: parley-shared-spaces-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'Reusable playbooks for Parley''s assistant: a SKILL.md plus optional bundled documents, addressed by slug.'
  name: Parley Skills API
  slug: parley-skills-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: Folders from Google Drive, Microsoft, Dropbox, Box, or Egnyte that Parley keeps up to date in a project's, account's, contact's, or shared space's files, or the Library, through your own connection to
  name: Parley Syncs API
  slug: parley-syncs-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: A task is a to-do with a status, assignee, and due date, optionally about one project, account, or contact.
  name: Parley Tasks API
  slug: parley-tasks-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: 'Starting points your organization reuses: a project template holds the field values, tasks, and folders a new project starts with, and questionnaire and documents templates fill shared spaces. Parley'''
  name: Parley Templates API
  slug: parley-templates-api
- baseURL: https://api.parley.so/v1
  baseurl_source: declared
  description: The people in your organization, and the caller.
  name: Parley Users API
  slug: parley-users-api
artifact_total: 39
asyncapis:
- description: ''
  name: Parley Webhooks
  slug: parley-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/parley/agentic-access/parley-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parley-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/parley/plans/parley-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parley-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parley/rules/parley-rules.yml
  title: ''
  type: Spectral
  url: rules/parley-rules.yml
- group: design
  href: https://artifacts.apis.io/parley/json-ld/parley-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/parley-context.jsonld
- group: design
  href: https://artifacts.apis.io/parley/vocabulary/parley-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parley-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/parley/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/parley/asyncapi/parley-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parley-webhooks.yml
- group: design
  href: https://artifacts.apis.io/parley/data-model/parley-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parley-data-model.yml
- group: design
  href: https://artifacts.apis.io/parley/conventions/parley-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parley-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.parley.so/
- group: auth
  href: https://artifacts.apis.io/parley/security/parley-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parley-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parley/security/parley-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parley-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parley/security/parley-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parley-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parley/scopes/parley-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parley-scopes.yml
- group: design
  href: https://artifacts.apis.io/parley/lifecycle/parley-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parley-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parley/errors/parley-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parley-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parley/conformance/parley-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parley-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parley/llms/parley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parley-llms.txt
- group: other
  href: https://artifacts.apis.io/parley/a2a/parley-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parley-a2a.yml
- group: agent
  href: https://artifacts.apis.io/parley/mcp/parley-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/parley-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parley/well-known/parley-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parley-well-known.yml
- group: other
  href: https://artifacts.apis.io/parley/hosts/parley-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parley-hosts.yml
- group: build
  href: https://artifacts.apis.io/parley/integrations/parley-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/parley-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/parley/vendors/parley-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parley-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parley/authentication/parley-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parley-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.parley.so/
- group: auth
  href: https://artifacts.apis.io/parley/security/parley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parley-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parley.so/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parley.so/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.parley.so/get-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parley.so/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.parley.so/
- group: start
  title: ''
  type: Login
  url: https://auth.parley.so/en/login
- group: start
  title: ''
  type: SignUp
  url: https://auth.parley.so/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.parley.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.parley.so/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parley-legal-ai
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.parley.so/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.parley.so/privacy-policy
created: '2026-12-23'
description: Parley is a legal AI agent for law firms that delivers finished legal work - drafting, exhibit assembly, research and form-filling - and manages cases as Projects (matters), Accounts (client organizations) and Contacts. It publishes a REST API at api.parley.so/v1 with a public OpenAPI 3.1 contract, a remote OAuth-protected MCP server at api.parley.so/mcp for Claude, ChatGPT, Claude Code and Codex, and a Mintlify documentation site with llms.txt, an A2A agent card and a published agent skill. Parley is backed by Y Combinator.
image: https://framerusercontent.com/images/vJxGqK2CL2BSCfTgAENW5b0zk.png
json_schemas:
- name: Account
  property_count: 10
  slug: parley-account
- name: AutomationRun
  property_count: 12
  slug: parley-automation-run
- name: Automation
  property_count: 13
  slug: parley-automation
- name: Contact
  property_count: 13
  slug: parley-contact
- name: Field
  property_count: 16
  slug: parley-field
- name: Project
  property_count: 11
  slug: parley-project
jsonld:
- class_count: 87
  name: Parley Context
  property_count: 80
  slug: parley-context
layout: provider
mcp_servers:
- description: Parley's hosted remote MCP server. The OpenAPI info.description states "The MCP server at /mcp offers the same data as a smaller set of tools." Docs give the server URL https://api.parley.so/mcp for C
  name: Parley MCP Server
  slug: parley-mcp-server
modified: '2026-12-23'
name: Parley
nav: Providers
network: true
overview: 'Parley publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Activity API, Automations API, and 14 more. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Case Management.


  The Parley catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Parley''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, signup flow, and 32 more developer resources.'
plans:
- name: Parley Plans Pricing
  plan_count: 2
  slug: parley-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Parley Rate Limits
  slug: parley-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Parley API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 5
  slug: parley-rules
scopes:
- name: Parley Scopes
  scope_count: 1
  slug: parley-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.19
      facet: regulatory
      mean: 15.1
      score: 49.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.79
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Parley Authentication
  slug: parley-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parley Domain Security
  slug: parley-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Parley Vulnerability Disclosure
  slug: parley-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Parley Trust Center
  slug: parley-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 4
skills:
- name: parley-add-and-read-a-file
  slug: parley-add-and-read-a-file
  url: https://artifacts.apis.io/parley/skills/parley-add-and-read-a-file.md
- name: parley-open-a-matter
  slug: parley-open-a-matter
  url: https://artifacts.apis.io/parley/skills/parley-open-a-matter.md
- name: parley
  slug: parley-provider-skill
  url: https://artifacts.apis.io/parley/skills/parley-provider-skill.md
- name: parley-run-the-agent
  slug: parley-run-the-agent
  url: https://artifacts.apis.io/parley/skills/parley-run-the-agent.md
slug: parley
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Case Management
- Law Firms
- AI Agents
- MCP
website: https://www.parley.so/
---
