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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: ThreatConnect Agentic Access
  operation_count: 234
  slug: threatconnectinc-agentic-access
  summary_line: 234 operations · 67 acting
api_count: 1
apis:
- description: 'The older v2 ThreatConnect REST API, documented on docs.threatconnect.com, covering owners, indicators, groups, associations, attributes, tags, security labels, victims, the Batch API, custom metrics '
  name: ThreatConnect REST API v2
  slug: threatconnect-rest-api-v2
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Artifact Types API from ThreatConnect, for artifact types.
  name: ThreatConnect Artifact Types API
  slug: threatconnectinc-artifact-types-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Artifacts API from ThreatConnect, for artifacts.
  name: ThreatConnect Artifacts API
  slug: threatconnectinc-artifacts-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Attribute Types API from ThreatConnect, for attribute types.
  name: ThreatConnect Attribute Types API
  slug: threatconnectinc-attribute-types-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Case Attributes API from ThreatConnect, for case attributes.
  name: ThreatConnect Case Attributes API
  slug: threatconnectinc-case-attributes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Cases API from ThreatConnect, for cases.
  name: ThreatConnect Cases API
  slug: threatconnectinc-cases-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The CommonIndicators API from ThreatConnect, for commonindicators.
  name: ThreatConnect Common Indicators API
  slug: threatconnectinc-commonindicators-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Exclusion List API from ThreatConnect, for exclusion list.
  name: ThreatConnect Exclusion List API
  slug: threatconnectinc-exclusion-list-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Group Attributes API from ThreatConnect, for group attributes.
  name: ThreatConnect Group Attributes API
  slug: threatconnectinc-group-attributes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Groups API from ThreatConnect, for groups.
  name: ThreatConnect Groups API
  slug: threatconnectinc-groups-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Indicator Attributes API from ThreatConnect, for indicator attributes.
  name: ThreatConnect Indicator Attributes API
  slug: threatconnectinc-indicator-attributes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Indicators API from ThreatConnect, for indicators.
  name: ThreatConnect Indicators API
  slug: threatconnectinc-indicators-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The IntelRequirements API from ThreatConnect, for intelrequirements.
  name: ThreatConnect Intel Requirements API
  slug: threatconnectinc-intelrequirements-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The IntelRequirementsCategories API from ThreatConnect, for intelrequirementscategories.
  name: ThreatConnect Intel Requirements Categories API
  slug: threatconnectinc-intelrequirementscategories-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The IntelRequirementsResults API from ThreatConnect, for intelrequirementsresults.
  name: ThreatConnect Intel Requirements Results API
  slug: threatconnectinc-intelrequirementsresults-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The IntelRequirementsSubtypes API from ThreatConnect, for intelrequirementssubtypes.
  name: ThreatConnect Intel Requirements Subtypes API
  slug: threatconnectinc-intelrequirementssubtypes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Job API from ThreatConnect, for job.
  name: ThreatConnect Job API
  slug: threatconnectinc-job-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Jobs API from ThreatConnect, for jobs.
  name: ThreatConnect Jobs API
  slug: threatconnectinc-jobs-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Notes API from ThreatConnect, for notes.
  name: ThreatConnect Notes API
  slug: threatconnectinc-notes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Notifications API from ThreatConnect, for notifications.
  name: ThreatConnect Notifications API
  slug: threatconnectinc-notifications-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Owner Roles API from ThreatConnect, for owner roles.
  name: ThreatConnect Owner Roles API
  slug: threatconnectinc-owner-roles-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Owners API from ThreatConnect, for owners.
  name: ThreatConnect Owners API
  slug: threatconnectinc-owners-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Playbook API from ThreatConnect, for playbook.
  name: ThreatConnect Playbook API
  slug: threatconnectinc-playbook-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Playbooks API from ThreatConnect, for playbooks.
  name: ThreatConnect Playbooks API
  slug: threatconnectinc-playbooks-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Posts API from ThreatConnect, for posts.
  name: ThreatConnect Posts API
  slug: threatconnectinc-posts-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Security Labels API from ThreatConnect, for security labels.
  name: ThreatConnect Security Labels API
  slug: threatconnectinc-security-labels-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The System Roles API from ThreatConnect, for system roles.
  name: ThreatConnect System Roles API
  slug: threatconnectinc-system-roles-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Tags API from ThreatConnect, for tags.
  name: ThreatConnect Tags API
  slug: threatconnectinc-tags-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Tasks API from ThreatConnect, for tasks.
  name: ThreatConnect Tasks API
  slug: threatconnectinc-tasks-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The User Groups API from ThreatConnect, for user groups.
  name: ThreatConnect User Groups API
  slug: threatconnectinc-user-groups-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Users API from ThreatConnect, for users.
  name: ThreatConnect Users API
  slug: threatconnectinc-users-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Victim Attributes API from ThreatConnect, for victim attributes.
  name: ThreatConnect Victim Attributes API
  slug: threatconnectinc-victim-attributes-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The VictimAssets API from ThreatConnect, for victimassets.
  name: ThreatConnect Victim Assets API
  slug: threatconnectinc-victimassets-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Victims API from ThreatConnect, for victims.
  name: ThreatConnect Victims API
  slug: threatconnectinc-victims-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Workflow Events API from ThreatConnect, for workflow events.
  name: ThreatConnect Workflow Events API
  slug: threatconnectinc-workflow-events-api
- baseURL: https://app.threatconnect.com/api
  baseurl_source: declared
  description: The Workflow Templates API from ThreatConnect, for workflow templates.
  name: ThreatConnect Workflow Templates API
  slug: threatconnectinc-workflow-templates-api
artifact_total: 53
common:
- group: agent
  href: https://artifacts.apis.io/threatconnectinc/agentic-access/threatconnectinc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/threatconnectinc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/rules/threatconnectinc-rules.yml
  title: ''
  type: Spectral
  url: rules/threatconnectinc-rules.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/json-ld/threatconnectinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threatconnectinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/threatconnectinc/vocabulary/threatconnectinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threatconnectinc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/threatconnectinc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/data-model/threatconnectinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threatconnectinc-data-model.yml
- group: build
  href: https://artifacts.apis.io/threatconnectinc/cli/threatconnectinc-cli.yml
  title: ''
  type: CLI
  url: cli/threatconnectinc-cli.yml
- group: operate
  href: https://artifacts.apis.io/threatconnectinc/changelog/threatconnectinc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/threatconnectinc-changelog.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/conventions/threatconnectinc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/threatconnectinc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/threatconnectinc/authentication/threatconnectinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threatconnectinc-authentication.yml
- group: operate
  href: https://artifacts.apis.io/threatconnectinc/lifecycle/threatconnectinc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/threatconnectinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/lifecycle/threatconnectinc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/threatconnectinc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/errors/threatconnectinc-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/threatconnectinc-error-codes.yml
- group: design
  href: https://artifacts.apis.io/threatconnectinc/conformance/threatconnectinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threatconnectinc-conformance.yml
- group: other
  href: https://artifacts.apis.io/threatconnectinc/overlays/threatconnectinc-threatconnect-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/threatconnectinc-threatconnect-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/threatconnectinc/llms/threatconnectinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threatconnectinc-llms.txt
- group: build
  href: https://artifacts.apis.io/threatconnectinc/mcp/threatconnectinc-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/threatconnectinc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/threatconnectinc/mcp/threatconnectinc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/threatconnectinc-mcp.yml
- group: other
  href: https://artifacts.apis.io/threatconnectinc/hosts/threatconnectinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/threatconnectinc-hosts.yml
- group: build
  href: https://artifacts.apis.io/threatconnectinc/integrations/threatconnectinc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/threatconnectinc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/threatconnectinc/vendors/threatconnectinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/threatconnectinc-vendors.yml
- group: build
  href: https://artifacts.apis.io/threatconnectinc/packages/threatconnectinc-packages.yml
  title: ''
  type: SDKs
  url: packages/threatconnectinc-packages.yml
- group: build
  href: https://artifacts.apis.io/threatconnectinc/packages/threatconnectinc-packages.yml
  title: ''
  type: Packages
  url: packages/threatconnectinc-packages.yml
- group: auth
  href: https://artifacts.apis.io/threatconnectinc/security/threatconnectinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threatconnectinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threatconnect.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.threatconnect.com/en/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.threatconnect.com/en/latest/rest_api/rest_api.html
- group: docs
  title: ''
  type: APIReference
  url: https://threatconnect.readme.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.threatconnect.com/en/latest/rest_api/quick_start.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.threatconnect.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThreatConnect-Inc
- group: start
  title: ''
  type: Login
  url: https://partners.threatconnect.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dataminr.com/tc-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dataminr.com/tc-privacy-policy/
created: '2026-12-23'
description: ThreatConnect, Inc. builds a threat intelligence platform (TIP) and security orchestration and response tooling that lets security teams aggregate, analyze and act on threat intelligence. Its developer documentation covers the ThreatConnect REST API (v2 and v3), which provides programmatic access to ThreatConnect data such as indicators, groups, cases, tags, security labels, victims and playbooks over HTTP with JSON results, plus TAXII 1.x and 2.1 services, Python, Java and JavaScript SDKs and the TcEx app framework. ThreatConnect was acquired by Dataminr; threatconnect.com now redirects to dataminr.com, while the ThreatConnect developer docs, knowledge base and API reference remain published under the ThreatConnect name.
image: https://avatars.githubusercontent.com/u/8444128?v=4
json_schemas:
- name: Artifact
  property_count: 24
  slug: threatconnectinc-artifact
- name: Case
  property_count: 40
  slug: threatconnectinc-case
- name: Group
  property_count: 65
  slug: threatconnectinc-group
- name: Indicator
  property_count: 71
  slug: threatconnectinc-indicator
- name: IntelRequirement
  property_count: 24
  slug: threatconnectinc-intel-requirement
- name: Task
  property_count: 22
  slug: threatconnectinc-task
jsonld:
- class_count: 88
  name: Threatconnectinc Context
  property_count: 375
  slug: threatconnectinc-context
layout: provider
mcp_servers:
- description: Hosted MCP server documented by ThreatConnect/Dataminr that exposes an Agentic TIP (ThreatConnect) instance v3 REST API as MCP tools. Every instance exposes POST /api/v3/mcp (JSON-RPC 2.0, MCP protoco
  name: ThreatConnect (Dataminr) Agentic TIP MCP Server
  slug: threatconnect-dataminr-agentic-tip-mcp-server
modified: '2026-12-24'
name: ThreatConnect
nav: Providers
network: true
overview: 'ThreatConnect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Artifact Types API, Artifacts API, Attribute Types API, and 33 more. Tagged areas include Company, Cybersecurity, Threat Intelligence, Security Orchestration, and TAXII.


  The ThreatConnect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ThreatConnect''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: ThreatConnect Plans Pricing
  plan_count: 0
  slug: threatconnectinc-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: ThreatConnect Rate Limits
  slug: threatconnectinc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ThreatConnect API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 14
  slug: threatconnectinc-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.92
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ThreatConnect Authentication
  slug: threatconnectinc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ThreatConnect Domain Security
  slug: threatconnectinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: open-case
  slug: threatconnectinc-open-case
  url: https://artifacts.apis.io/threatconnectinc/skills/threatconnectinc-open-case.md
- name: publish-intel-group
  slug: threatconnectinc-publish-intel-group
  url: https://artifacts.apis.io/threatconnectinc/skills/threatconnectinc-publish-intel-group.md
- name: triage-indicator
  slug: threatconnectinc-triage-indicator
  url: https://artifacts.apis.io/threatconnectinc/skills/threatconnectinc-triage-indicator.md
slug: threatconnectinc
tags:
- Company
- Cybersecurity
- Threat Intelligence
- Security Orchestration
- TAXII
- Incident Response
website: https://threatconnect.com
---
