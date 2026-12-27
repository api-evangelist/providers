---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Episerver Agentic Access
  operation_count: 110
  slug: episerver-com-agentic-access
  summary_line: 110 operations · 50 acting
api_count: 1
apis:
- description: SOAP 1.1 web services for Optimizely Campaign (formerly Episerver Campaign, originally optivo broadmail) covering recipients, recipient lists and filters, mailings, split mailings, reporting, blacklis
  name: Optimizely Campaign SOAP API
  slug: optimizely-campaign-soap-api
- description: REST API for Optimizely Campaign (formerly Episerver Campaign) documented as an operation-by-operation reference at docs.optimizely.com/campaign/api (endpoints of the form https://api.campaign.episerv
  name: Optimizely Campaign REST API
  slug: optimizely-campaign-rest-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define characteristics of audiences that decide the experiences they will be included in
  name: Episerver Attributes API
  slug: episerver-com-attributes-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Get a list of bucketing decisions for a visitor.
  name: Episerver Attribution API
  slug: episerver-com-attribution-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define who can be included in your Experiments
  name: Episerver Audiences API
  slug: episerver-com-audiences-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Group Experiments that share aggregated metrics
  name: Episerver Campaigns API
  slug: episerver-com-campaigns-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Get a list of changes by project.
  name: Episerver Change History API
  slug: episerver-com-change-history-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Collaborators API from Episerver, for collaborators.
  name: Episerver Collaborators API
  slug: episerver-com-collaborators-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Custom Fields API from Episerver, for custom fields.
  name: Episerver Custom Fields API
  slug: episerver-com-custom-fields-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Run experiments on environment-specific datafiles
  name: Episerver Environments API
  slug: episerver-com-environments-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define Events that you want to track
  name: Episerver Events API
  slug: episerver-com-events-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Build user experiences and measure their effects
  name: Episerver Experiments API
  slug: episerver-com-experiments-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The ExperimentSummary API from Episerver, for experimentsummary.
  name: Episerver Experiment Summary API
  slug: episerver-com-experimentsummary-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Get credentials to access experimentation events export data.
  name: Episerver Export Credentials API
  slug: episerver-com-export-credentials-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define reusable templates for making changes in the visual editor
  name: Episerver Extensions API
  slug: episerver-com-extensions-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Create Features and parameterize them using Variables for parts of your application you'd like to toggle, roll out, or experiment on. <br><br> **Note** **-** If you are using a Targeted Rollouts Legac
  name: Episerver Features API
  slug: episerver-com-features-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Make experiments and campaigns mutually exclusive from each other using Exclusion Groups
  name: Episerver Groups API
  slug: episerver-com-groups-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Holdouts API from Episerver, for holdouts.
  name: Episerver Holdouts API
  slug: episerver-com-holdouts-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Impressions Usage API from Episerver, for impressions usage.
  name: Episerver Impressions Usage API
  slug: episerver-com-impressions-usage-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: 'A List Attribute is a set of user identifiers that you have uploaded to Optimizely. Membership in a list can be used to define an Optimizely audience, so you can target experiments and campaigns only '
  name: Episerver List Attributes API
  slug: episerver-com-list-attributes-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define where your Experiments can run
  name: Episerver Pages API
  slug: episerver-com-pages-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Plan & Usage information for current account
  name: Episerver Plan API
  slug: episerver-com-plan-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Group Campaigns and Experiments in a single javascript file
  name: Episerver Projects API
  slug: episerver-com-projects-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Recommendations API from Episerver, for recommendations.
  name: Episerver Recommendations API
  slug: episerver-com-recommendations-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Reports API from Episerver, for reports.
  name: Episerver Reports API
  slug: episerver-com-reports-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Define Scheduled Jobs to be executed on a regular, recurring basis
  name: Episerver Scheduled Jobs API
  slug: episerver-com-scheduled-jobs-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Search across multiple entities
  name: Episerver Search API
  slug: episerver-com-search-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Each Section represents a different variable in a Multivariate Test.
  name: Episerver Sections API
  slug: episerver-com-sections-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: Manage information about Subject Access Requests (includes GDPR)
  name: Episerver Subject Access Requests API
  slug: episerver-com-subject-access-requests-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: User related information for the current account
  name: Episerver User API
  slug: episerver-com-user-api
- baseURL: https://api.optimizely.com/v2
  baseurl_source: declared
  description: The Webhooks API from Episerver, for webhooks.
  name: Episerver Webhooks API
  slug: episerver-com-webhooks-api
artifact_total: 52
common:
- group: agent
  href: https://artifacts.apis.io/episerver-com/agentic-access/episerver-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/episerver-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/episerver-com/rate-limits/episerver-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/episerver-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/episerver-com/plans/episerver-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/episerver-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/rules/episerver-com-rules.yml
  title: ''
  type: Spectral
  url: rules/episerver-com-rules.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/json-ld/episerver-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/episerver-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/episerver-com/vocabulary/episerver-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/episerver-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/episerver-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/data-model/episerver-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/episerver-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/episerver-com/changelog/episerver-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/episerver-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/conventions/episerver-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/episerver-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.optimizely.com/trust-center/security
- group: auth
  href: https://artifacts.apis.io/episerver-com/security/episerver-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/episerver-com-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/episerver-com/lifecycle/episerver-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/episerver-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/lifecycle/episerver-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/episerver-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/errors/episerver-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/episerver-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/episerver-com/conformance/episerver-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/episerver-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/episerver-com/overlays/episerver-com-mcp-tools-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/episerver-com-mcp-tools-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/episerver-com/llms/episerver-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/episerver-com-llms.txt
- group: build
  href: https://artifacts.apis.io/episerver-com/mcp/episerver-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/episerver-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/episerver-com/mcp/episerver-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/episerver-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/episerver-com/hosts/episerver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/episerver-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/episerver-com/integrations/episerver-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/episerver-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/episerver-com/vendors/episerver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/episerver-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/episerver-com/packages/episerver-com-packages.yml
  title: ''
  type: SDKs
  url: packages/episerver-com-packages.yml
- group: build
  href: https://artifacts.apis.io/episerver-com/packages/episerver-com-packages.yml
  title: ''
  type: Packages
  url: packages/episerver-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optimizely.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.optimizely.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optimizely.com/legal/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.optimizely.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.optimizely.com/company/press
- group: start
  title: ''
  type: Login
  url: https://www.optimizely.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developers.optimizely.com/content-management-system/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developers.optimizely.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.campaign.episerver.net/rest/{clientId}/webhooks/{webhookId}/activate
- group: auth
  href: https://artifacts.apis.io/episerver-com/scopes/episerver-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/episerver-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/episerver-com/authentication/episerver-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/episerver-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/episerver-com/security/episerver-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/episerver-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/episerver-com/security/episerver-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/episerver-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/episerver-com/security/episerver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/episerver-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.episerver.com
created: '2026-12-15'
description: Episerver was a Swedish-founded digital experience platform (DXP) vendor known for its .NET content management and commerce software. After acquiring the experimentation company Optimizely in 2020, Episerver reintroduced itself as Optimizely in January 2021, adopting that name for the whole organization (per Optimizely's own press release). The episerver.com domain now redirects to www.optimizely.com, where the combined company publishes its content management, commerce, experimentation and data platform products and its developer documentation. Recorded here as a harvest stub (vc-portfolio source; backed by Northzone); the active developer surface is profiled under the Optimizely brand.
image: https://images3.cmp.optimizely.com/Zz1hOTU5MjFjNDY5MWYxMWYxOTU5NmZlODFjZDBjMWExMg==?width=1200
json_schemas:
- name: Campaign
  property_count: 25
  slug: episerver-com-campaign
- name: Experiment
  property_count: 31
  slug: episerver-com-experiment
- name: ExperimentUpdate
  property_count: 16
  slug: episerver-com-experiment-update
- name: Page
  property_count: 15
  slug: episerver-com-page
- name: Project
  property_count: 17
  slug: episerver-com-project
- name: SubjectAccessRequest
  property_count: 13
  slug: episerver-com-subject-access-request
jsonld:
- class_count: 114
  name: Episerver Com Context
  property_count: 299
  slug: episerver-com-context
layout: provider
mcp_servers:
- description: Hosted (remote) MCP server published by Optimizely (Episerver renamed itself Optimizely in January 2021) that connects AI clients to Optimizely Experimentation to query projects, flags, experiments an
  name: Optimizely Experimentation MCP server
  slug: optimizely-experimentation-mcp-server
modified: '2026-12-15'
name: Episerver
nav: Providers
network: true
overview: 'Episerver publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Attributes API, Attribution API, Audiences API, and 28 more. Tagged areas include Company, Digital Experience Platform, Content Management, Commerce, and Experimentation.


  The Episerver catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Episerver''s developer surface includes changelog, support, pricing, getting-started guide, documentation, authentication, and 34 more developer resources.'
plans:
- name: Episerver Plans Pricing
  plan_count: 1
  slug: episerver-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Episerver Rate Limits
  slug: episerver-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Episerver API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 11
  slug: episerver-com-rules
scopes:
- name: Episerver Scopes
  scope_count: 3
  slug: episerver-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.54
      facet: regulatory
      mean: 15.1
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.23
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.4
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 85.7
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Episerver Authentication
  slug: episerver-com-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Episerver Domain Security
  slug: episerver-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Episerver Vulnerability Disclosure
  slug: episerver-com-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Episerver Trust Center
  slug: episerver-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: manage-feature-environments
  slug: episerver-com-manage-feature-environments
  url: https://artifacts.apis.io/episerver-com/skills/episerver-com-manage-feature-environments.md
- name: manage-project-webhooks
  slug: episerver-com-manage-project-webhooks
  url: https://artifacts.apis.io/episerver-com/skills/episerver-com-manage-project-webhooks.md
- name: read-experiment-results
  slug: episerver-com-read-experiment-results
  url: https://artifacts.apis.io/episerver-com/skills/episerver-com-read-experiment-results.md
- name: run-an-experiment
  slug: episerver-com-run-an-experiment
  url: https://artifacts.apis.io/episerver-com/skills/episerver-com-run-an-experiment.md
slug: episerver-com
tags:
- Company
- Digital Experience Platform
- Content Management
- Commerce
- Experimentation
- Optimizely
- Rebranded
website: http://www.episerver.com
---
