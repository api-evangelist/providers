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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 58
  human_in_the_loop: 2
  name: Qwiet Ai Agentic Access
  operation_count: 150
  slug: qwiet-ai-agentic-access
  summary_line: 150 operations · 58 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Notification and alerting related endpoints (such as webhooks)
  name: Qwiet Ai Alerting API
  slug: qwiet-ai-alerting-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The analyze API from Qwiet Ai — 2 operation(s) for analyze.
  name: Qwiet Ai Analyze API
  slug: qwiet-ai-analyze-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The user-created groups of applications. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec?action=collection%2
  name: Qwiet Ai App Groups API
  slug: qwiet-ai-app-groups-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The user-created application labels. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/30743751-da3c929b-651f-414c-993c-ee2b2573b2f4?action=collection%2Ffo
  name: Qwiet Ai App Labels API
  slug: qwiet-ai-app-labels-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The applications submitted for analysis. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-e9d0bf19-30bd-46f4-b40c-9df03d2a463a?action=collection%2
  name: Qwiet Ai Apps API
  slug: qwiet-ai-apps-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The AutoFix suggestions for findings in applications. Harness SAST and SCA AutoFix uses large language models (LLMs) to generate potential code fix suggestions for findings produced by Qwiet AI by Har
  name: Qwiet Ai Autofix API
  slug: qwiet-ai-autofix-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage the Azure Boards integration.
  name: Qwiet Ai Azureboard API
  slug: qwiet-ai-azureboard-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The branch information for scans of applications.
  name: Qwiet Ai Branches API
  slug: qwiet-ai-branches-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The text threads (with individual comments ordered by time) attached to findings. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-49dbc330-9cb4-4
  name: Qwiet Ai Comments API
  slug: qwiet-ai-comments-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Multi-Language Apps are groups of applications that are scanned together as a single application. This is useful for applications that are a compound of various programming languages and configuration
  name: Qwiet Ai Compounds API
  slug: qwiet-ai-compounds-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The results of a scan (which can include vulnerabilities, secrets, or insights). [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-156075f8-c7cf-4e
  name: Qwiet Ai Findings API
  slug: qwiet-ai-findings-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints for downloading backups of an organization's data.
  name: Qwiet Ai Org Backup API
  slug: qwiet-ai-org-backup-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The logical grouping (e.g., tenant/account) within Qwiet that defines a set of users, teams, and applications. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-colle
  name: Qwiet Ai Orgs API
  slug: qwiet-ai-orgs-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Roles-based access control (RBAC) allows you to control the permissions users in an organization are granted. The permissions granted to a user are additive. The base level of a user's permission is d
  name: Qwiet Ai Rbac API
  slug: qwiet-ai-rbac-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The summaries of applications and their findings for a specific organization. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-b675d7af-bdd5-49a4-
  name: Qwiet Ai Reports API
  slug: qwiet-ai-reports-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints allowing orgs to configure Qwiet to act as a SAML service provider (SP) that uses the customer's identity provider (IdP) to log users in. [![Run in Postman](https://run.pstmn
  name: Qwiet Ai SAML API
  slug: qwiet-ai-saml-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints for generating and downloading SARIF reports for applications.
  name: Qwiet Ai Sarif API
  slug: qwiet-ai-sarif-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The saved searches endpoints allow users to save specific search queries for organization and app findings
  name: Qwiet Ai Saved Searches API
  slug: qwiet-ai-saved-searches-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The summaries of software composition analysis (SCA) results for apps in an organization. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/30743751-08a1d6
  name: Qwiet Ai Sca API
  slug: qwiet-ai-sca-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The instances where Qwiet AI by Harness is invoked to identify findings in an application. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-dc6a68
  name: Qwiet Ai Scans API
  slug: qwiet-ai-scans-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Scopes define the type of resource and the operation that you can perform with the access token you bear. For example, `scans:create` means that the bearer of the token with this scope can create scan
  name: Qwiet Ai Scopes API
  slug: qwiet-ai-scopes-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The integration endpoints enabling users to set up a Slack integration.
  name: Qwiet Ai Slack API
  slug: qwiet-ai-slack-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage team-level configuration.
  name: Qwiet Ai Team Config API
  slug: qwiet-ai-team-config-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Used to authenticate with the API. Can be issued by org admins. Each access token is owned by the org that issued it. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/ru
  name: Qwiet Ai Tokens API
  slug: qwiet-ai-tokens-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: Users pertains the users in general as qwiet.ai users and of each org as organization users.
  name: Qwiet Ai Users API
  slug: qwiet-ai-users-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The specific instances of an application scanned using Qwiet AI by Harness. [![Run in Postman](https://run.pstmn.io/button.svg)](https://god.gw.postman.com/run-collection/9829310-d8e4a6f2-bdce-4807-a8
  name: Qwiet Ai Versions API
  slug: qwiet-ai-versions-api
- baseURL: https://app.shiftleft.io/api/v4
  baseurl_source: declared
  description: The endpoints to manage the Wiz integration.
  name: Qwiet Ai Wiz API
  slug: qwiet-ai-wiz-api
artifact_total: 67
asyncapis:
- description: ''
  name: Qwiet Ai Alerting Webhooks
  slug: qwiet-ai-alerting-webhooks
collections:
- collection_type: open
  name: alerting API
  slug: open-qwiet-ai-alerting-api
- collection_type: open
  name: alerting analyze API
  slug: open-qwiet-ai-analyze-api
- collection_type: open
  name: alerting app_groups API
  slug: open-qwiet-ai-app-groups-api
- collection_type: open
  name: alerting app_labels API
  slug: open-qwiet-ai-app-labels-api
- collection_type: open
  name: alerting apps API
  slug: open-qwiet-ai-apps-api
- collection_type: open
  name: alerting autofix API
  slug: open-qwiet-ai-autofix-api
- collection_type: open
  name: alerting azureboard API
  slug: open-qwiet-ai-azureboard-api
- collection_type: open
  name: alerting branches API
  slug: open-qwiet-ai-branches-api
- collection_type: open
  name: alerting comments API
  slug: open-qwiet-ai-comments-api
- collection_type: open
  name: alerting compounds API
  slug: open-qwiet-ai-compounds-api
- collection_type: open
  name: alerting findings API
  slug: open-qwiet-ai-findings-api
- collection_type: open
  name: alerting org_backup API
  slug: open-qwiet-ai-org-backup-api
- collection_type: open
  name: alerting orgs API
  slug: open-qwiet-ai-orgs-api
- collection_type: open
  name: alerting rbac API
  slug: open-qwiet-ai-rbac-api
- collection_type: open
  name: alerting reports API
  slug: open-qwiet-ai-reports-api
- collection_type: open
  name: alerting SAML API
  slug: open-qwiet-ai-saml-api
- collection_type: open
  name: alerting sarif API
  slug: open-qwiet-ai-sarif-api
- collection_type: open
  name: alerting saved_searches API
  slug: open-qwiet-ai-saved-searches-api
- collection_type: open
  name: alerting sca API
  slug: open-qwiet-ai-sca-api
- collection_type: open
  name: alerting scans API
  slug: open-qwiet-ai-scans-api
- collection_type: open
  name: alerting scopes API
  slug: open-qwiet-ai-scopes-api
- collection_type: open
  name: alerting slack API
  slug: open-qwiet-ai-slack-api
- collection_type: open
  name: alerting team_config API
  slug: open-qwiet-ai-team-config-api
- collection_type: open
  name: alerting tokens API
  slug: open-qwiet-ai-tokens-api
- collection_type: open
  name: alerting users API
  slug: open-qwiet-ai-users-api
- collection_type: open
  name: alerting versions API
  slug: open-qwiet-ai-versions-api
- collection_type: open
  name: alerting wiz API
  slug: open-qwiet-ai-wiz-api
common:
- group: commercial
  href: https://artifacts.apis.io/qwiet-ai/plans/qwiet-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qwiet-ai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/qwiet-ai/capabilities/qwiet-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/qwiet-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://qwiet.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.harness.io/docs/sast-and-sca/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shiftleft.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shiftleft.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shiftleft.io/inspect/getting-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.shiftleft.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ShiftLeftSecurity
- group: operate
  title: ''
  type: Support
  url: https://www.harness.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.harness.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harness.io/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harness.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/qwiet-ai/authentication/qwiet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwiet-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qwiet-ai/security/qwiet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwiet-ai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/lifecycle/qwiet-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qwiet-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/conventions/qwiet-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qwiet-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/errors/qwiet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qwiet-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/data-model/qwiet-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qwiet-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/conformance/qwiet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qwiet-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/qwiet-ai/overlays/qwiet-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/qwiet-ai-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/packages/qwiet-ai-packages.yml
  title: ''
  type: Packages
  url: packages/qwiet-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/packages/qwiet-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/qwiet-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/qwiet-ai/cli/qwiet-ai-cli.yml
  title: ''
  type: CLI
  url: cli/qwiet-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/mcp/qwiet-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qwiet-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qwiet-ai/asyncapi/qwiet-ai-alerting-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qwiet-ai-alerting-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/llms/qwiet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qwiet-ai-llms.txt
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/9829310-3251cbed-4ae3-4b06-8cad-c8748e49c7ec
- group: company
  title: ''
  type: Blog
  url: https://qwiet.ai/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shiftleft.io
- group: operate
  href: https://artifacts.apis.io/qwiet-ai/lifecycle/qwiet-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/qwiet-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/qwiet-ai/agentic-access/qwiet-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qwiet-ai-agentic-access.yml
created: '2026-07-17'
description: Qwiet AI (by Harness, formerly ShiftLeft) is an application security testing platform that unifies SAST, SCA, secrets, IaC, and container scanning with AI-assisted AutoFix remediation. The Qwiet AI API v4 (https://app.shiftleft.io/api/v4) lets teams programmatically manage applications, run and read code scans, work with findings and source-to-sink data flows, request and apply AutoFix recommendations, look up package CVEs (Intelligent SCA), manage RBAC/teams/tokens, and configure alerting webhooks and Slack notifications. Qwiet also ships a first-party CLI (`sl`), a published MCP server (harness-code-security-mcp), and packaged agent skills, making its code-security workflows agent-ready. Surfaced as a portfolio company of Mayfield and enriched from the provider's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Qwiet Ai Finops
  primary_unit: ''
  service_category: ''
  slug: qwiet-ai-finops
  template: true
image: https://docs.shiftleft.io/img/sl-logo.svg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 15 tools listed.
  name: Qwiet Ai MCP Server
  slug: harness-code-security-mcp
modified: '2026-08-08'
name: Qwiet Ai
nav: Providers
network: true
overview: 'Qwiet Ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Alerting API, Analyze API, App Groups API, and 24 more. Tagged areas include Company, Security, Application Security, SAST, and Software Composition Analysis.


  The Qwiet Ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qwiet Ai''s developer surface includes documentation, API reference, getting-started guide, support, pricing, authentication, CLI, and 26 more developer resources.'
plans:
- name: Qwiet Ai Plans Pricing
  plan_count: 3
  slug: qwiet-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Qwiet Ai API Rules
  rule_count: 56
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 18
  slug: qwiet-ai-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.1
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 83.3
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/qwiet-ai/qwiet-ai-2026-08-17T081438.png
security:
- kind: authentication
  name: Qwiet Ai Authentication
  slug: qwiet-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qwiet Ai Domain Security
  slug: qwiet-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: autofix-vuln
  slug: qwiet-ai-autofix-vuln
- name: run-security-scan
  slug: qwiet-ai-run-security-scan
- name: setup-harness-code-security-mcp
  slug: qwiet-ai-setup-harness-code-security-mcp
- name: setup-harness-code-security-mcp
  slug: qwiet-ai-setup-mcp
- name: triage-vuln
  slug: qwiet-ai-triage-vuln
slug: qwiet-ai
tags:
- Company
- Security
- Application Security
- SAST
- Software Composition Analysis
- Code Security
- Vulnerability Management
- DevSecOps
- autofix
website: https://qwiet.ai
---
