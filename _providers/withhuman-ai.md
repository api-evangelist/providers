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
    agent_skills: documented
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
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 5
  name: withHuman Agentic Access
  operation_count: 124
  slug: withhuman-ai-agentic-access
  summary_line: 124 operations · 69 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: Who the session belongs to. Read the current member, their organization and permissions.
  name: withHuman Account API
  slug: withhuman-ai-account-api
- baseURL: /
  baseurl_source: spec
  description: What an adapter calls on behalf of a running agent. Create an instance and get its credential, ask for approval of a tool call, and wait for the answer.
  name: withHuman Agent Approval Protocol API
  slug: withhuman-ai-agent-approval-protocol-api
- baseURL: /
  baseurl_source: spec
  description: Connect an agent from a developer machine. The agent asks for a code, a person approves it in the browser, and the agent exchanges the code for a credential. A withHuman extension, not part of the pro
  name: withHuman Agent enrollment API
  slug: withhuman-ai-agent-enrollment-api
- baseURL: /
  baseurl_source: spec
  description: Agents are the AI systems that ask for approval. Each agent has instances, and each instance holds a credential it uses to call the API.
  name: withHuman Agents API
  slug: withhuman-ai-agents-api
- baseURL: /
  baseurl_source: spec
  description: 'Personal API keys let a script act as you outside the browser: a whk_ bearer that carries a subset of your own permissions, changes with your permissions, and dies with your membership. Mint one, list'
  name: withHuman API keys API
  slug: withhuman-ai-api-keys-api
- baseURL: /
  baseurl_source: spec
  description: The rules every approval request runs through, as an ordered list of blocks. A block can approve or deny a request, send it to a person, or pass it to the next block.
  name: withHuman Approval pipelines API
  slug: withhuman-ai-approval-pipelines-api
- baseURL: /
  baseurl_source: spec
  description: The organization's append-only log of what happened and who did it, and the request timeline it tells.
  name: withHuman Audit API
  slug: withhuman-ai-audit-api
- baseURL: /
  baseurl_source: spec
  description: An escalation path decides who reviews a request once the pipeline hands it to a person, and what happens when nobody answers in time.
  name: withHuman Escalation paths API
  slug: withhuman-ai-escalation-paths-api
- baseURL: /
  baseurl_source: spec
  description: Invite people to the organization by email.
  name: withHuman Invitations API
  slug: withhuman-ai-invitations-api
- baseURL: /
  baseurl_source: spec
  description: The people in the organization, their status, and their permissions.
  name: withHuman Members API
  slug: withhuman-ai-members-api
- baseURL: /
  baseurl_source: spec
  description: The review queue is where approval requests wait for a person to approve or deny them. These endpoints list the queue, retrieve one request, claim it while you look at it, and record your decision.
  name: withHuman Review queue API
  slug: withhuman-ai-review-queue-api
- baseURL: /
  baseurl_source: spec
  description: Groups of members. A team can be an escalation target, and its members inherit the team's permissions.
  name: withHuman Teams API
  slug: withhuman-ai-teams-api
- baseURL: /
  baseurl_source: spec
  description: A webhook endpoint is a URL on a service of yours that a pipeline's webhook block can ask for an outcome.
  name: withHuman Webhook endpoints API
  slug: withhuman-ai-webhook-endpoints-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/withhuman-ai/capabilities/withhuman-ai-capability-edges.yml
  title: withHuman Business Capability Map
  type: CapabilityMap
  url: capabilities/withhuman-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/withhuman-ai/agentic-access/withhuman-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withhuman-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/withhuman-ai/plans/withhuman-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withhuman-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/rules/withhuman-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/withhuman-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/json-ld/withhuman-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withhuman-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/withhuman-ai/vocabulary/withhuman-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withhuman-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/withhuman-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/data-model/withhuman-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withhuman-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/withhuman-ai/cli/withhuman-ai-cli.yml
  title: ''
  type: CLI
  url: cli/withhuman-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/conventions/withhuman-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/withhuman-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/conventions/withhuman-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withhuman-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/authentication/withhuman-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withhuman-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/errors/withhuman-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/withhuman-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/withhuman-ai/conformance/withhuman-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withhuman-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withhuman-ai/llms/withhuman-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withhuman-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/well-known/withhuman-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/withhuman-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/well-known/withhuman-ai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/withhuman-ai-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/well-known/withhuman-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/withhuman-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/withhuman-ai/well-known/withhuman-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withhuman-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/withhuman-ai/hosts/withhuman-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withhuman-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/withhuman-ai/vendors/withhuman-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withhuman-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://withhuman.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withhuman.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://withhuman.ai/support
- group: auth
  title: ''
  type: Security
  url: https://withhuman.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withhuman.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://withhuman.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://withhuman.ai/docs/getting-started/overview
- group: docs
  title: ''
  type: APIReference
  url: https://withhuman.ai/docs/reference/overview
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/security/withhuman-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/withhuman-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/withhuman-ai/security/withhuman-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withhuman-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withhuman.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://withhuman.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://withhuman.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://withhuman.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withHumanAI
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withhuman.ai
created: '2026-11-28'
description: withHuman provides an approval layer for AI agents, enabling human oversight of consequential actions performed by autonomous systems. The platform offers tools to define approval pipelines, set escalation paths, and audit agent activity, ensuring compliance and safety in AI-driven workflows. It supports integration via MCP gateway, API keys, and SDKs for various programming environments, targeting enterprises seeking controlled AI automation.
image: https://withhuman.ai/og.png
json_schemas:
- name: APIKey
  property_count: 19
  slug: withhuman-ai-apikey
- name: ApprovalRouting
  property_count: 16
  slug: withhuman-ai-approval-routing
- name: OrganizationAPIKeyCreated
  property_count: 20
  slug: withhuman-ai-organization-apikey-created
- name: PipelineReferences
  property_count: 5
  slug: withhuman-ai-pipeline-references
- name: RequestApprovalPipelinePreviewRequest
  property_count: 4
  slug: withhuman-ai-request-approval-pipeline-preview-request
- name: RequestApprovalPipelinePreview
  property_count: 8
  slug: withhuman-ai-request-approval-pipeline-preview
jsonld:
- class_count: 120
  name: Withhuman Ai Context
  property_count: 256
  slug: withhuman-ai-context
layout: provider
modified: '2026-11-28'
name: withHuman
nav: Providers
network: true
overview: 'withHuman publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Agent Approval Protocol API, Agent enrollment API, and 10 more. Tagged areas include Company, Artificial Intelligence, Human-in-the-loop, Approval, and Automation.


  The withHuman catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  withHuman''s developer surface includes CLI, authentication, support, changelog, getting-started guide, API reference, documentation, and 30 more developer resources.'
plans:
- name: withHuman Plans Pricing
  plan_count: 2
  slug: withhuman-ai-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: withHuman API Rules
  rule_count: 57
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 15
  slug: withhuman-ai-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.91
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: withHuman Authentication
  slug: withhuman-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: withHuman Domain Security
  slug: withhuman-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: withHuman Vulnerability Disclosure
  slug: withhuman-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: withhuman-ai-create-and-populate-team
  slug: withhuman-ai-create-and-populate-team
  url: https://artifacts.apis.io/withhuman-ai/skills/withhuman-ai-create-and-populate-team.md
slug: withhuman-ai
tags:
- Company
- Artificial Intelligence
- Human-in-the-loop
- Approval
- Automation
website: https://withhuman.ai/
---
