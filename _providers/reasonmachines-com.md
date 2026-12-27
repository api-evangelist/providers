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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 184
  human_in_the_loop: 6
  name: Reason Machines Agentic Access
  operation_count: 313
  slug: reasonmachines-com-agentic-access
  summary_line: 313 operations · 184 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Verify a key and resolve the organization it belongs to.
  name: Reason Machines Account API
  slug: reasonmachines-com-account-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Agent Auth API from Reason Machines — 2 operation(s) for agent auth.
  name: Reason Machines Agent Auth API
  slug: reasonmachines-com-agent-auth-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Agent network API from Reason Machines — 21 operation(s) for agent network.
  name: Reason Machines Agent network API
  slug: reasonmachines-com-agent-network-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Files uploaded to the organization and shared with sessions, downloaded via short-lived signed URLs.
  name: Reason Machines Attachments API
  slug: reasonmachines-com-attachments-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: An append-only record of changes made within the organization.
  name: Reason Machines Audit Logs API
  slug: reasonmachines-com-audit-logs-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'The older form of Loops. Prefer the Loops under a Reason (listReasonLoops, createReasonLoop), which take every wake: schedule, webhook, GitHub, Slack. Use these for what Loops do not carry yet: a run'''
  name: Reason Machines Automations API
  slug: reasonmachines-com-automations-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Capabilities API from Reason Machines — 1 operation(s) for capabilities.
  name: Reason Machines Capabilities API
  slug: reasonmachines-com-capabilities-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Automated senior-engineer reviews posted on pull requests and merge requests.
  name: Reason Machines Change Request Reviews API
  slug: reasonmachines-com-change-request-reviews-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Checkpoint artifacts API from Reason Machines — 14 operation(s) for checkpoint artifacts.
  name: Reason Machines Checkpoint artifacts API
  slug: reasonmachines-com-checkpoint-artifacts-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Keyless cloud sign-in for sessions: Reason''s OIDC issuer facts and the AWS, Google Cloud and Azure connections a workspace trusts, including which run triggers each one signs in.'
  name: Reason Machines Cloud Access API
  slug: reasonmachines-com-cloud-access-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Computers API from Reason Machines — 2 operation(s) for computers.
  name: Reason Machines Computers API
  slug: reasonmachines-com-computers-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Connections API from Reason Machines — 2 operation(s) for connections.
  name: Reason Machines Connections API
  slug: reasonmachines-com-connections-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Billing-aligned usage: daily consumption and billing cycles.'
  name: Reason Machines Consumption API
  slug: reasonmachines-com-consumption-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Owned Mac and headless Device identity, bounded enrollment and root grants.
  name: Reason Machines Devices API
  slug: reasonmachines-com-devices-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Direct web API from Reason Machines — 2 operation(s) for direct web.
  name: Reason Machines Direct web API
  slug: reasonmachines-com-direct-web-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Execution contexts API from Reason Machines — 5 operation(s) for execution contexts.
  name: Reason Machines Execution contexts API
  slug: reasonmachines-com-execution-contexts-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Report problems with the API or these docs to the Reason team.
  name: Reason Machines Feedback API
  slug: reasonmachines-com-feedback-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Linked source-control accounts and the repositories they expose.
  name: Reason Machines Git Connections API
  slug: reasonmachines-com-git-connections-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Git Plugins API from Reason Machines — 2 operation(s) for git plugins.
  name: Reason Machines Git Plugins API
  slug: reasonmachines-com-git-plugins-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Jobs API from Reason Machines — 8 operation(s) for jobs.
  name: Reason Machines Jobs API
  slug: reasonmachines-com-jobs-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Standing work a Reason does, woken by a schedule or an event: a webhook, a GitHub event or a Slack message. Each wake opens or continues a Session of the Reason; webhook events that share a correlatio'
  name: Reason Machines Loops API
  slug: reasonmachines-com-loops-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Named Workspace queues served by headless workers. Sessions target a Machine by name and wait for a free worker; more workers serve more Sessions concurrently.
  name: Reason Machines Machines API
  slug: reasonmachines-com-machines-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Org-level Model Context Protocol servers exposed to the agent. Secret values are write-only.
  name: Reason Machines MCP Servers API
  slug: reasonmachines-com-mcp-servers-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: People in an organization and their pending invites.
  name: Reason Machines Members API
  slug: reasonmachines-com-members-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'What Reasons remember across Sessions. Each Session starts by reading MEMORY.md (a short index) and the list of topic notes, and reads a note when its topic comes up. `personal` memory belongs to one '
  name: Reason Machines Memory API
  slug: reasonmachines-com-memory-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Aggregate analytics over sessions, change requests, and usage.
  name: Reason Machines Metrics API
  slug: reasonmachines-com-metrics-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Network policy API from Reason Machines — 1 operation(s) for network policy.
  name: Reason Machines Network policy API
  slug: reasonmachines-com-network-policy-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Onboarding API from Reason Machines — 5 operation(s) for onboarding.
  name: Reason Machines Onboarding API
  slug: reasonmachines-com-onboarding-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The top-level tenant. Create, read, update, and delete organizations.
  name: Reason Machines Organizations API
  slug: reasonmachines-com-organizations-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'The HTML pages Reasons make: charts, dashboards and reports a person reads in the chat, opens full size, shares and finds in a Reason''s Library. List and read the pages you may see, make one in a Reas'
  name: Reason Machines Pages API
  slug: reasonmachines-com-pages-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'The plugin catalog (catalog connectors, custom MCP servers, native app connectors): install, browser OAuth sign-in, bundled skills and per-Reason settings. Never returns credentials.'
  name: Reason Machines Plugins API
  slug: reasonmachines-com-plugins-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Previews API from Reason Machines — 4 operation(s) for previews.
  name: Reason Machines Previews API
  slug: reasonmachines-com-previews-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Deprecated: a project is a Reason with the same id. Use the Reasons operations; these remain for existing clients.'
  name: Reason Machines Projects API
  slug: reasonmachines-com-projects-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Configure Bring-Your-Own-Key (BYOK) API keys and subscription credentials for model providers. Secret values are write-only.
  name: Reason Machines Provider credentials API
  slug: reasonmachines-com-provider-credentials-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Start here. A Reason is the long-running agent a person keeps: their main Reason and named ones, each with its own instructions, default model and repositories, conversation, Loops and Sessions. Give '
  name: Reason Machines Reasons API
  slug: reasonmachines-com-reasons-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Connected repositories, their indexing state, and generated wikis.
  name: Reason Machines Repositories API
  slug: reasonmachines-com-repositories-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Role assignments that govern what each member can do.
  name: Reason Machines Roles API
  slug: reasonmachines-com-roles-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Encrypted credentials injected into the agent''s sandbox. Write-only: values can be set but never read back.'
  name: Reason Machines Secrets API
  slug: reasonmachines-com-secrets-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'A Session is one run of work inside a Reason: every Reason message and Loop wake runs in one, and createSession starts one directly for a single unattended task with a pass/fail outcome. Its transcrip'
  name: Reason Machines Sessions API
  slug: reasonmachines-com-sessions-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Organization configuration: namespaced settings and the run tag policy.'
  name: Reason Machines Settings API
  slug: reasonmachines-com-settings-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: Reusable instruction bundles Reason selects semantically from their descriptions for matching agent tasks.
  name: Reason Machines Skills API
  slug: reasonmachines-com-skills-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Tools API from Reason Machines — 5 operation(s) for tools.
  name: Reason Machines Tools API
  slug: reasonmachines-com-tools-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: The Transcription API from Reason Machines — 1 operation(s) for transcription.
  name: Reason Machines Transcription API
  slug: reasonmachines-com-transcription-api
- baseURL: https://api.reasonmachines.com
  baseurl_source: declared
  description: 'Follow a whole workspace without polling each Session. streamWorkspaceChanges is a Server-Sent Events stream of view revisions: when a topic''s revision moves, re-read that view. streamWorkspaceEvents '
  name: Reason Machines Workspace events API
  slug: reasonmachines-com-workspace-events-api
artifact_total: 61
asyncapis:
- description: ''
  name: Reasonmachines Com Webhooks
  slug: reasonmachines-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/reasonmachines-com/capabilities/reasonmachines-com-capability-edges.yml
  title: Reason Machines Business Capability Map
  type: CapabilityMap
  url: capabilities/reasonmachines-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reasonmachines-com/agentic-access/reasonmachines-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reasonmachines-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reasonmachines-com/plans/reasonmachines-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reasonmachines-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/rules/reasonmachines-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reasonmachines-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/json-ld/reasonmachines-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reasonmachines-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/vocabulary/reasonmachines-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reasonmachines-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reasonmachines-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/asyncapi/reasonmachines-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reasonmachines-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/data-model/reasonmachines-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reasonmachines-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/conventions/reasonmachines-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reasonmachines-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/conventions/reasonmachines-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reasonmachines-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reasonmachines-com/security/reasonmachines-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/reasonmachines-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/errors/reasonmachines-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reasonmachines-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reasonmachines-com/conformance/reasonmachines-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reasonmachines-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reasonmachines-com/llms/reasonmachines-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reasonmachines-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/reasonmachines-com/well-known/reasonmachines-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/reasonmachines-com-security.txt
- group: agent
  href: https://artifacts.apis.io/reasonmachines-com/well-known/reasonmachines-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reasonmachines-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/reasonmachines-com/hosts/reasonmachines-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reasonmachines-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reasonmachines-com/vendors/reasonmachines-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reasonmachines-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://reasonmachines.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://reasonmachines.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/reasonmachines-com/authentication/reasonmachines-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reasonmachines-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/reasonmachines-com/security/reasonmachines-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reasonmachines-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reasonmachines-com/security/reasonmachines-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reasonmachines-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reasonmachines.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reasonmachines.com
- group: company
  title: ''
  type: Blog
  url: https://reasonmachines.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://reasonmachines.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reasonmachines.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reasonmachines.com/privacy-policy
created: '2026-11-23'
description: Reason Machines builds AI agents that collaborate to automate complex workflows, helping engineers maximize AI usage while minimizing cost. Backed by Y Combinator (F26), the platform offers a suite of tools for building, deploying, and managing AI-driven agents, with integrations for popular services and a focus on scalability and security. Over 20,000 engineers use Reason Machines to streamline tasks, orchestrate multi-step processes, and create custom AI solutions across industries.
image: https://reasonmachines.com/blog-covers/home-coding-agent-og.jpg
json_schemas:
- name: ComputersList
  property_count: 6
  slug: reasonmachines-com-computers-list
- name: CreateSession
  property_count: 39
  slug: reasonmachines-com-create-session
- name: ManagedDevice
  property_count: 31
  slug: reasonmachines-com-managed-device
- name: ProviderOAuthLoginResponse
  property_count: 1
  slug: reasonmachines-com-provider-oauth-login-response
- name: SessionCreateResponse
  property_count: 17
  slug: reasonmachines-com-session-create-response
- name: Session
  property_count: 66
  slug: reasonmachines-com-session
jsonld:
- class_count: 120
  name: Reasonmachines Com Context
  property_count: 411
  slug: reasonmachines-com-context
layout: provider
modified: '2026-11-23'
name: Reason Machines
nav: Providers
network: true
overview: 'Reason Machines publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Account API, Agent Auth API, Agent network API, and 41 more. Tagged areas include Artificial Intelligence, Automation, Platform, Software-as-a-Service, and Machine Learning.


  The Reason Machines catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Reason Machines'' developer surface includes API reference, authentication, documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Reason Machines Plans Pricing
  plan_count: 24
  slug: reasonmachines-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Reason Machines API Rules
  rule_count: 60
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 16
  slug: reasonmachines-com-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 52.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.32
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.1
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Reason Machines Authentication
  slug: reasonmachines-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Reason Machines Domain Security
  slug: reasonmachines-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Reason Machines Vulnerability Disclosure
  slug: reasonmachines-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: reasonmachines-com-create-and-fetch-session
  slug: reasonmachines-com-create-and-fetch-session
  url: https://artifacts.apis.io/reasonmachines-com/skills/reasonmachines-com-create-and-fetch-session.md
- name: reasonmachines-com-create-and-retrieve-project
  slug: reasonmachines-com-create-and-retrieve-project
  url: https://artifacts.apis.io/reasonmachines-com/skills/reasonmachines-com-create-and-retrieve-project.md
- name: reasonmachines-com-onboarding-import-flow
  slug: reasonmachines-com-onboarding-import-flow
  url: https://artifacts.apis.io/reasonmachines-com/skills/reasonmachines-com-onboarding-import-flow.md
slug: reasonmachines-com
tags:
- Artificial Intelligence
- Automation
- Platform
- Software-as-a-Service
- Machine Learning
- Company
website: https://reasonmachines.com/
---
