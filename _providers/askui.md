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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 1
  name: AskUI Agentic Access
  operation_count: 46
  slug: askui-agentic-access
  summary_line: 46 operations · 31 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The access-tokens API from AskUI — 6 operation(s) for access-tokens.
  name: AskUI Access Tokens API
  slug: askui-access-tokens-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The agent-executions API from AskUI — 2 operation(s) for agent-executions.
  name: AskUI Agent Executions API
  slug: askui-agent-executions-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The agents API from AskUI — 3 operation(s) for agents.
  name: AskUI Agents API
  slug: askui-agents-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The analytics API from AskUI — 1 operation(s) for analytics.
  name: AskUI Analytics API
  slug: askui-analytics-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The auth API from AskUI — 2 operation(s) for auth.
  name: AskUI Auth API
  slug: askui-auth-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The billing API from AskUI — 4 operation(s) for billing.
  name: AskUI Billing API
  slug: askui-billing-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The dashboard API from AskUI — 1 operation(s) for dashboard.
  name: AskUI Dashboard API
  slug: askui-dashboard-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The files API from AskUI — 3 operation(s) for files.
  name: AskUI Files API
  slug: askui-files-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The invites API from AskUI — 3 operation(s) for invites.
  name: AskUI Invites API
  slug: askui-invites-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The runner-jobs API from AskUI — 3 operation(s) for runner-jobs.
  name: AskUI Runner Jobs API
  slug: askui-runner-jobs-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The runs API from AskUI — 1 operation(s) for runs.
  name: AskUI Runs API
  slug: askui-runs-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The schedules API from AskUI — 2 operation(s) for schedules.
  name: AskUI Schedules API
  slug: askui-schedules-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The tools API from AskUI — 1 operation(s) for tools.
  name: AskUI Tools API
  slug: askui-tools-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The workspace-memberships API from AskUI — 3 operation(s) for workspace-memberships.
  name: AskUI Workspace Memberships API
  slug: askui-workspace-memberships-api
- baseURL: https://workspaces.askui.com
  baseurl_source: declared
  description: The workspaces API from AskUI — 2 operation(s) for workspaces.
  name: AskUI Workspaces API
  slug: askui-workspaces-api
artifact_total: 39
collections:
- collection_type: open
  name: AskUI Workspaces access-tokens API
  slug: open-askui-access-tokens-api
- collection_type: open
  name: AskUI Workspaces access-tokens agent-executions API
  slug: open-askui-agent-executions-api
- collection_type: open
  name: AskUI Workspaces access-tokens agents API
  slug: open-askui-agents-api
- collection_type: open
  name: AskUI Workspaces access-tokens analytics API
  slug: open-askui-analytics-api
- collection_type: open
  name: AskUI Workspaces access-tokens auth API
  slug: open-askui-auth-api
- collection_type: open
  name: AskUI Workspaces access-tokens billing API
  slug: open-askui-billing-api
- collection_type: open
  name: AskUI Workspaces access-tokens dashboard API
  slug: open-askui-dashboard-api
- collection_type: open
  name: AskUI Workspaces access-tokens files API
  slug: open-askui-files-api
- collection_type: open
  name: AskUI Workspaces access-tokens invites API
  slug: open-askui-invites-api
- collection_type: open
  name: AskUI Workspaces access-tokens runner-jobs API
  slug: open-askui-runner-jobs-api
- collection_type: open
  name: AskUI Workspaces access-tokens runs API
  slug: open-askui-runs-api
- collection_type: open
  name: AskUI Workspaces access-tokens schedules API
  slug: open-askui-schedules-api
- collection_type: open
  name: AskUI Workspaces access-tokens tools API
  slug: open-askui-tools-api
- collection_type: open
  name: AskUI Workspaces access-tokens workspace-memberships API
  slug: open-askui-workspace-memberships-api
- collection_type: open
  name: AskUI access-tokens workspaces API
  slug: open-askui-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/askui/plans/askui-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askui-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.askui.com/blog/index.html
- group: company
  title: ''
  type: BlogRSS
  url: https://www.askui.com/rss.xml
- group: other
  href: https://artifacts.apis.io/askui/capabilities/askui-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/askui-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/askui/privacy/askui-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askui-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askui/compliance/askui-compliance.yml
  title: ''
  type: Attestations
  url: compliance/askui-compliance.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.askui.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.askui.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.askui.com/04-reference/07-workspace-service
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.askui.com/01-tutorials/tutorials-overview
- group: start
  title: ''
  type: Quickstart
  url: https://docs.askui.com/01-tutorials/01-your-first-agent
- group: operate
  title: ''
  type: Support
  url: mailto:support@askui.com
- group: company
  title: ''
  type: Blog
  url: https://www.askui.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/askui
- group: start
  title: ''
  type: SignUp
  url: https://hub.askui.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askui.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askui.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/askui/packages/askui-packages.yml
  title: ''
  type: Packages
  url: packages/askui-packages.yml
- group: build
  href: https://artifacts.apis.io/askui/packages/askui-packages.yml
  title: ''
  type: SDKs
  url: packages/askui-packages.yml
- group: build
  href: https://artifacts.apis.io/askui/cli/askui-cli.yml
  title: ''
  type: CLI
  url: cli/askui-cli.yml
- group: agent
  href: https://artifacts.apis.io/askui/mcp/askui-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/askui-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askui/llms/askui-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askui-llms.txt
- group: agent
  href: https://artifacts.apis.io/askui/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/askui/agentic-access/askui-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askui-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/askui/authentication/askui-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askui-authentication.yml
- group: design
  href: https://artifacts.apis.io/askui/errors/askui-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askui-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askui/conventions/askui-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askui-conventions.yml
- group: design
  href: https://artifacts.apis.io/askui/data-model/askui-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askui-data-model.yml
- group: design
  href: https://artifacts.apis.io/askui/conformance/askui-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askui-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.askui.com
- group: other
  href: https://artifacts.apis.io/askui/overlays/askui-workspace-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/askui-workspace-service-overlay.yaml
- group: design
  href: https://artifacts.apis.io/askui/lifecycle/askui-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/askui-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.askui.com
- group: operate
  href: https://artifacts.apis.io/askui/changelog/askui-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askui-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.askui.com/05-additional-resources/release-notes/01-askui-suite
- group: auth
  href: https://artifacts.apis.io/askui/security/askui-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/askui-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/askui/security/askui-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askui-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.askui.com
created: '2026-07-17'
description: AskUI is a German (Karlsruhe-based) company building agentic test automation and computer-use agents for any interface. Its vision agents observe the screen, reason, and act — clicking, typing, and extracting data without DOM queries or brittle UI selectors — across Windows, macOS, Linux, Android, iOS, and embedded/HMI systems. The platform ships a Python Vision Agent SDK, a TypeScript SDK, the AskUI Suite (AgentOS runtime + AskUI Development Environment PowerShell CLI), and the AskUI Hub management console. Developers drive it programmatically through the AskUI Workspaces API — an OpenAPI 3.1 REST service for workspaces, agents, agent executions, access tokens, schedules, runs, files, usage, and billing. AskUI GmbH is ISO/IEC 27001:2022 certified and GDPR-aligned. Surfaced as a Seedcamp portfolio company and enriched into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: AskUI Finops
  primary_unit: ''
  service_category: ''
  slug: askui-finops
  template: true
image: https://files.askui.com/assets/logo/askui-logo-primary.png
layout: provider
modified: '2026-10-06'
name: AskUI
nav: Providers
network: true
overview: 'AskUI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Access Tokens API, Agent Executions API, Agents API, and 12 more. Tagged areas include Company, Test Automation, UI Automation, AI Agents, and Computer Use.


  The AskUI catalog on APIs.io includes 1 Spectral governance ruleset.


  AskUI''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, support, signup flow, and 31 more developer resources.'
plans:
- name: AskUI Plans Pricing
  plan_count: 3
  slug: askui-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: AskUI API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 7
  slug: askui-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 34
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 54.2
    discoverability: 71.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/askui/askui-2026-07-25T201426.png
security:
- kind: authentication
  name: AskUI Authentication
  slug: askui-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: AskUI Domain Security
  slug: askui-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AskUI Trust Center
  slug: askui-trust-center
  summary_line: ISO/IEC 27001:2022, GDPR
skill_count: 2
skills:
- name: Provision a workspace and mint an access token
  slug: askui-provision-workspace-and-token
- name: Create an agent and run an execution
  slug: askui-run-agent-execution
slug: askui
tags:
- Company
- Test Automation
- UI Automation
- AI Agents
- Computer Use
- Vision Agent
- Quality Assurance
- Mobile Testing
- RPA
website: https://www.askui.com
---
