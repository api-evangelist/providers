---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Teammates Agentic Access
  operation_count: 2
  slug: teammates-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.teammates.work/v1
  baseurl_source: declared
  description: The Assign API from Teammates — 1 operation(s) for assign.
  name: Teammates Assign API
  slug: teammates-assign-api
- baseURL: https://api.teammates.work/v1
  baseurl_source: declared
  description: The Assignment API from Teammates — 1 operation(s) for assignment.
  name: Teammates Assignment API
  slug: teammates-assignment-api
artifact_total: 9
asyncapis:
- description: ''
  name: Teammates Webhooks
  slug: teammates-webhooks
collections:
- collection_type: open
  name: Teammates SmartTools Assign API
  slug: open-teammates-assign-api
- collection_type: open
  name: Teammates SmartTools Assign Assignment API
  slug: open-teammates-assignment-api
common:
- group: other
  href: https://artifacts.apis.io/teammates/overlays/teammates-smarttools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/teammates-smarttools-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://teammates.work
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.teammates.work/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.teammates.work/capabilities/smart-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.teammates.work/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.teammates.work/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teammates.work/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.teammates.work/public/create-a-teammate
- group: start
  title: ''
  type: Login
  url: https://app.teammates.work/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teammates.work/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teammates.work/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@teammates.work
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teammates-work
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.teammates.work/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/teammates_work
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teammates-work/
- group: operate
  href: https://artifacts.apis.io/teammates/changelog/teammates-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teammates-changelog.yml
- group: agent
  href: https://artifacts.apis.io/teammates/llms/teammates-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teammates-llms.txt
- group: agent
  href: https://artifacts.apis.io/teammates/mcp/teammates-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/teammates-mcp.yml
- group: design
  href: https://artifacts.apis.io/teammates/asyncapi/teammates-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teammates-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/teammates/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/teammates/conventions/teammates-conventions.yml
  title: ''
  type: Conventions
  url: conventions/teammates-conventions.yml
- group: design
  href: https://artifacts.apis.io/teammates/data-model/teammates-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teammates-data-model.yml
- group: auth
  href: https://artifacts.apis.io/teammates/security/teammates-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teammates-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/teammates/agentic-access/teammates-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teammates-agentic-access.yml
created: '2026-07-17'
description: Teammates ("AI that works") is Super Duper Labs' end-to-end platform for designing and managing a virtual AI workforce. Companies create AI teammates that autonomously execute natural-language assignments across the SaaS tools their human teams already use — Salesforce, GitHub, Gmail, Slack, Google Workspace, Microsoft 365, Jira, HubSpot and more — through Smart Tools connections, reusable skills, event-driven rules and triggers, a secure password manager, and human-in-the-loop escalation. The public SmartTools API (api.teammates.work/v1) lets developers enqueue assignments against a named tool with a natural-language prompt and retrieve results by polling or webhook. Usage-based pricing (Team / Business / Enterprise). Backed by Matrix Partners.
image: https://cdn.prod.website-files.com/66f1c713e9cce059a0faaf67/683bb044870f2478d1e2f664_page-cover-default.jpg
layout: provider
modified: '2026-07-21'
name: Teammates
nav: Providers
network: true
overview: 'Teammates publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Assign API and Assignment API. Tagged areas include Company, B2B, Artificial Intelligence, AI Agents, and Virtual Workforce.


  The Teammates catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Teammates'' developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, changelog, and 18 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Teammates API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: teammates-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 15.1
      score: 8.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 16.0
    contract_governance: 13.6
    contract_quality: 50.9
    developer_ergonomics: 44.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teammates/teammates-2026-08-17T082257.png
security:
- kind: domain-security
  name: Teammates Domain Security
  slug: teammates-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Run a Teammates assignment
  slug: teammates-run-assignment
  url: https://artifacts.apis.io/teammates/skills/teammates-run-assignment.md
slug: teammates
tags:
- Company
- B2B
- Artificial Intelligence
- AI Agents
- Virtual Workforce
- Automation
- Productivity
- Software-as-a-Service
- MCP
website: https://teammates.work
---
