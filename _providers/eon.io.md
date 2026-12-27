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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 12
  name: Eon.io Agentic Access
  operation_count: 251
  slug: eon.io-agentic-access
  summary_line: 251 operations · 138 acting · 12 human-in-the-loop
api_count: 2
apis:
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Access Requests API from Eon.io, for access requests.
  name: Eon.io Access Requests API
  slug: eon.io-access-requests-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Require approval before sensitive actions can run.
  name: Eon.io Action Approvals API
  slug: eon.io-action-approvals-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Admin API from Eon.io, for admin.
  name: Eon.io Admin API
  slug: eon.io-admin-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Affiliates API from Eon.io, for affiliates.
  name: Eon.io Affiliates API
  slug: eon.io-affiliates-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The Auth API from Eon.io, for auth.
  name: Eon.io Auth API
  slug: eon.io-auth-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Define and manage backup policies and schedules.
  name: Eon.io Backup Policies API
  slug: eon.io-backup-policies-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The backupPostureControls API from Eon.io, for backupposturecontrols.
  name: Eon.io Backup Posture Controls API
  slug: eon.io-backupposturecontrols-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The backups API from Eon.io, for backups.
  name: Eon.io Backups API
  slug: eon.io-backups-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Access billing and usage metering information.
  name: Eon.io Billing API
  slug: eon.io-billing-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Cli API from Eon.io, for cli.
  name: Eon.io Cli API
  slug: eon.io-cli-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Manage connected cloud accounts onboarded to Eon.
  name: Eon.io Connected Accounts API
  slug: eon.io-connected-accounts-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Connectors API from Eon.io, for connectors.
  name: Eon.io Connectors API
  slug: eon.io-connectors-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Console API from Eon.io, for console.
  name: Eon.io Console API
  slug: eon.io-console-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Console Link API from Eon.io, for console link.
  name: Eon.io Console Link API
  slug: eon.io-console-link-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Coupons API from Eon.io, for coupons.
  name: Eon.io Coupons API
  slug: eon.io-coupons-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The dashboard API from Eon.io, for dashboard.
  name: Eon.io Dashboard API
  slug: eon.io-dashboard-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Manage database snapshots and their recovery points.
  name: Eon.io Database Snapshots API
  slug: eon.io-database-snapshots-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Datasets API from Eon.io, for datasets.
  name: Eon.io Datasets API
  slug: eon.io-datasets-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Design Partners API from Eon.io, for design partners.
  name: Eon.io Design Partners API
  slug: eon.io-design-partners-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Education API from Eon.io, for education.
  name: Eon.io Education API
  slug: eon.io-education-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Estimate API from Eon.io, for estimate.
  name: Eon.io Estimate API
  slug: eon.io-estimate-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Feedback API from Eon.io, for feedback.
  name: Eon.io Feedback API
  slug: eon.io-feedback-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Stop threat detectors from reporting findings for chosen files, tables and databases.
  name: Eon.io Finding Exclusions API
  slug: eon.io-finding-exclusions-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Front Doors API from Eon.io, for front doors.
  name: Eon.io Front Doors API
  slug: eon.io-front-doors-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Healthz API from Eon.io, for healthz.
  name: Eon.io Healthz API
  slug: eon.io-healthz-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The iam API from Eon.io, for iam.
  name: Eon.io Iam API
  slug: eon.io-iam-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Industries API from Eon.io, for industries.
  name: Eon.io Industries API
  slug: eon.io-industries-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Invites API from Eon.io, for invites.
  name: Eon.io Invites API
  slug: eon.io-invites-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Track backup, restore, and other asynchronous jobs.
  name: Eon.io Jobs API
  slug: eon.io-jobs-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Login API from Eon.io, for login.
  name: Eon.io Login API
  slug: eon.io-login-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Logout API from Eon.io, for logout.
  name: Eon.io Logout API
  slug: eon.io-logout-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Love API from Eon.io, for love.
  name: Eon.io Love API
  slug: eon.io-love-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Me API from Eon.io, for me.
  name: Eon.io Me API
  slug: eon.io-me-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Oauth API from Eon.io, for oauth.
  name: Eon.io OAuth API
  slug: eon.io-oauth-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Options API from Eon.io, for options.
  name: Eon.io Options API
  slug: eon.io-options-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The Projects API from Eon.io, for projects.
  name: Eon.io Projects API
  slug: eon.io-projects-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Quota API from Eon.io, for quota.
  name: Eon.io Quota API
  slug: eon.io-quota-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Referrals API from Eon.io, for referrals.
  name: Eon.io Referrals API
  slug: eon.io-referrals-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Discover and manage protected cloud resources.
  name: Eon.io Resources API
  slug: eon.io-resources-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: The restoreTemplates API from Eon.io, for restoretemplates.
  name: Eon.io Restore Templates API
  slug: eon.io-restoretemplates-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Rules API from Eon.io, for rules.
  name: Eon.io Rules API
  slug: eon.io-rules-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Signup API from Eon.io, for signup.
  name: Eon.io Signup API
  slug: eon.io-signup-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Sizes API from Eon.io, for sizes.
  name: Eon.io Sizes API
  slug: eon.io-sizes-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Manage resource snapshots and point-in-time recovery points.
  name: Eon.io Snapshots API
  slug: eon.io-snapshots-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Telemetry API from Eon.io, for telemetry.
  name: Eon.io Telemetry API
  slug: eon.io-telemetry-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Terms API from Eon.io, for terms.
  name: Eon.io Terms API
  slug: eon.io-terms-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Token API from Eon.io, for token.
  name: Eon.io Token API
  slug: eon.io-token-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The Usage API from Eon.io, for usage.
  name: Eon.io Usage API
  slug: eon.io-usage-api
- baseURL: https://%7Baccount-domain%7D.console.eon.io/api
  baseurl_source: declared
  description: Manage backup vaults that store snapshots.
  name: Eon.io Vaults API
  slug: eon.io-vaults-api
- baseURL: https://console.era.eon.io
  baseurl_source: declared
  description: The .well Known API from Eon.io, for .well known.
  name: Eon.io .well Known API
  slug: eon.io-well-known-api
artifact_total: 64
asyncapis:
- description: ''
  name: Eon.Io Webhooks
  slug: eon.io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/eon.io/capabilities/eon.io-capability-edges.yml
  title: Eon.io Business Capability Map
  type: CapabilityMap
  url: capabilities/eon.io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/eon.io/well-known/eon.io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eon.io-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/eon.io/well-known/eon.io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eon.io-well-known.yml
- group: agent
  href: https://artifacts.apis.io/eon.io/agentic-access/eon.io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eon.io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eon.io/rules/eon.io-rules.yml
  title: ''
  type: Spectral
  url: rules/eon.io-rules.yml
- group: design
  href: https://artifacts.apis.io/eon.io/json-ld/eon.io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eon.io-context.jsonld
- group: design
  href: https://artifacts.apis.io/eon.io/vocabulary/eon.io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eon.io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eon.io/asyncapi/eon.io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eon.io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/eon.io/data-model/eon.io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eon.io-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: design
  href: https://artifacts.apis.io/eon.io/errors/eon.io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eon.io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eon.io/conformance/eon.io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eon.io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eon.io/llms/eon.io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eon.io-llms.txt
- group: agent
  href: https://artifacts.apis.io/eon.io/mcp/eon.io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eon.io-mcp.yml
- group: other
  href: https://artifacts.apis.io/eon.io/hosts/eon.io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eon.io-hosts.yml
- group: other
  href: https://artifacts.apis.io/eon.io/vendors/eon.io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eon.io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eon.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eon.io/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://partnerportal.eon.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eon.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eon.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.eon.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eon-io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eon.io/data-protection/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.eon.io/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.eon.io/blog/nvidia
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eon.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.eon.io/whats-new/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eon.io/api/llms.txt
- group: auth
  href: https://artifacts.apis.io/eon.io/authentication/eon.io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eon.io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eon.io/security/eon.io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eon.io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eon.io/security/eon.io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eon.io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eon.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/era-devin-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/cursor-era-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/codex-era-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/claude-code-era-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/m365-copilot-eon-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/codex-eon-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/cursor-eon-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eon-io/claude-code-eon-plugin
created: '2026-12-01'
description: Eon provides an autonomous data foundation for the AI era, offering cloud‑native data protection, backup, and AI‑ready data services. Their platform secures, recovers, and prepares enterprise data across multi‑cloud environments, enabling real‑time analytics and AI model training while reducing storage costs and complexity.
image: https://cdn.prod.website-files.com/6728a53e42fda9e629eb3ed6/672a2f7a6d97e6ab9f07f37e_og.webp
json_schemas:
- name: AccessRequestBody
  property_count: 17
  slug: eon.io-access-request-body
- name: AffiliateRedeemRequest
  property_count: 18
  slug: eon.io-affiliate-redeem-request
- name: DesignPartnerSummary
  property_count: 20
  slug: eon.io-design-partner-summary
- name: EducationApplication
  property_count: 17
  slug: eon.io-education-application
- name: InviteAcceptRequest
  property_count: 18
  slug: eon.io-invite-accept-request
- name: StateMove
  property_count: 13
  slug: eon.io-state-move
jsonld:
- class_count: 120
  name: Eon.Io Context
  property_count: 257
  slug: eon.io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.eon.io.
  name: Eon.io MCP Server
  slug: eon-io-mcp-yml
modified: '2026-12-01'
name: Eon.io
nav: Providers
network: true
overview: 'Eon.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Access Requests API, Action Approvals API, Admin API, and 47 more. Tagged areas include Data, Cloud, Backup, Artificial Intelligence, and Security.


  The Eon.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Eon.io''s developer surface includes signup flow, pricing, getting-started guide, changelog, engineering blog, documentation, API reference, and 34 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Eon.io API Rules
  rule_count: 47
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 13
  slug: eon.io-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.2
    developer_ergonomics: 57.4
    discoverability: 86.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 34.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eon.io Authentication
  slug: eon.io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eon.io Domain Security
  slug: eon.io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eon.io Vulnerability Disclosure
  slug: eon.io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eon.io
tags:
- Data
- Cloud
- Backup
- Artificial Intelligence
- Security
website: https://www.eon.io/
---
