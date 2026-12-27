---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 164
  human_in_the_loop: 4
  name: FoxReach Agentic Access
  operation_count: 286
  slug: foxreach-io-agentic-access
  summary_line: 286 operations · 164 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-agency API from FoxReach, for v1-agency.
  name: FoxReach V1 Agency API
  slug: foxreach-io-v1-agency-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-analytics API from FoxReach, for v1-analytics.
  name: FoxReach V1 Analytics API
  slug: foxreach-io-v1-analytics-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-api-keys API from FoxReach, for v1-api-keys.
  name: FoxReach V1 API Keys API
  slug: foxreach-io-v1-api-keys-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-audit-log API from FoxReach, for v1-audit-log.
  name: FoxReach V1 Audit Log API
  slug: foxreach-io-v1-audit-log-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-billing API from FoxReach, for v1-billing.
  name: FoxReach V1 Billing API
  slug: foxreach-io-v1-billing-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-block-list API from FoxReach, for v1-block-list.
  name: FoxReach V1 Block List API
  slug: foxreach-io-v1-block-list-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-campaigns API from FoxReach, for v1-campaigns.
  name: FoxReach V1 Campaigns API
  slug: foxreach-io-v1-campaigns-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-copy API from FoxReach, for v1-copy.
  name: FoxReach V1 Copy API
  slug: foxreach-io-v1-copy-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-crm API from FoxReach, for v1-crm.
  name: FoxReach V1 CRM API
  slug: foxreach-io-v1-crm-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-email-accounts API from FoxReach, for v1-email-accounts.
  name: FoxReach V1 Email Accounts API
  slug: foxreach-io-v1-email-accounts-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-events API from FoxReach, for v1-events.
  name: FoxReach V1 Events API
  slug: foxreach-io-v1-events-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-inbox API from FoxReach, for v1-inbox.
  name: FoxReach V1 Inbox API
  slug: foxreach-io-v1-inbox-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-inbox-drafts API from FoxReach, for v1-inbox-drafts.
  name: FoxReach V1 Inbox Drafts API
  slug: foxreach-io-v1-inbox-drafts-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-jobs API from FoxReach, for v1-jobs.
  name: FoxReach V1 Jobs API
  slug: foxreach-io-v1-jobs-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-lead-fields API from FoxReach, for v1-lead-fields.
  name: FoxReach V1 Lead Fields API
  slug: foxreach-io-v1-lead-fields-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-lead-finder API from FoxReach, for v1-lead-finder.
  name: FoxReach V1 Lead Finder API
  slug: foxreach-io-v1-lead-finder-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-lead-labels API from FoxReach, for v1-lead-labels.
  name: FoxReach V1 Lead Labels API
  slug: foxreach-io-v1-lead-labels-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-lead-lists API from FoxReach, for v1-lead-lists.
  name: FoxReach V1 Lead Lists API
  slug: foxreach-io-v1-lead-lists-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-leads API from FoxReach, for v1-leads.
  name: FoxReach V1 Leads API
  slug: foxreach-io-v1-leads-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-managed-inboxes API from FoxReach, for v1-managed-inboxes.
  name: FoxReach V1 Managed Inboxes API
  slug: foxreach-io-v1-managed-inboxes-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-me API from FoxReach, for v1-me.
  name: FoxReach V1 Me API
  slug: foxreach-io-v1-me-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-notifications API from FoxReach, for v1-notifications.
  name: FoxReach V1 Notifications API
  slug: foxreach-io-v1-notifications-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-tags API from FoxReach, for v1-tags.
  name: FoxReach V1 Tags API
  slug: foxreach-io-v1-tags-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-templates API from FoxReach, for v1-templates.
  name: FoxReach V1 Templates API
  slug: foxreach-io-v1-templates-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-tracking-domains API from FoxReach, for v1-tracking-domains.
  name: FoxReach V1 Tracking Domains API
  slug: foxreach-io-v1-tracking-domains-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-verification API from FoxReach, for v1-verification.
  name: FoxReach V1 Verification API
  slug: foxreach-io-v1-verification-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-warmup API from FoxReach, for v1-warmup.
  name: FoxReach V1 Warmup API
  slug: foxreach-io-v1-warmup-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-webhooks API from FoxReach, for v1-webhooks.
  name: FoxReach V1 Webhooks API
  slug: foxreach-io-v1-webhooks-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-workspace API from FoxReach, for v1-workspace.
  name: FoxReach V1 Workspace API
  slug: foxreach-io-v1-workspace-api
- baseURL: https://api.foxreach.io
  baseurl_source: declared
  description: The v1-workspaces API from FoxReach, for v1-workspaces.
  name: FoxReach V1 Workspaces API
  slug: foxreach-io-v1-workspaces-api
artifact_total: 50
common:
- group: agent
  href: https://artifacts.apis.io/foxreach-io/agentic-access/foxreach-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foxreach-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/foxreach-io/rate-limits/foxreach-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foxreach-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foxreach-io/plans/foxreach-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foxreach-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/rules/foxreach-io-rules.yml
  title: ''
  type: Spectral
  url: rules/foxreach-io-rules.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/json-ld/foxreach-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/foxreach-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/foxreach-io/vocabulary/foxreach-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foxreach-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foxreach-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/data-model/foxreach-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/foxreach-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/foxreach-io/cli/foxreach-io-cli.yml
  title: ''
  type: CLI
  url: cli/foxreach-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/foxreach-io/changelog/foxreach-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/foxreach-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/conventions/foxreach-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foxreach-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/foxreach-io/authentication/foxreach-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foxreach-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/foxreach-io/lifecycle/foxreach-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/foxreach-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/lifecycle/foxreach-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/foxreach-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/errors/foxreach-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foxreach-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foxreach-io/conformance/foxreach-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foxreach-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/foxreach-io/overlays/foxreach-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/foxreach-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/foxreach-io/llms/foxreach-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foxreach-io-llms.txt
- group: build
  href: https://artifacts.apis.io/foxreach-io/mcp/foxreach-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/foxreach-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/foxreach-io/well-known/foxreach-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foxreach-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foxreach-io/hosts/foxreach-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foxreach-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/foxreach-io/integrations/foxreach-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/foxreach-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/foxreach-io/vendors/foxreach-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foxreach-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/foxreach-io/packages/foxreach-io-packages.yml
  title: ''
  type: SDKs
  url: packages/foxreach-io-packages.yml
- group: build
  href: https://artifacts.apis.io/foxreach-io/packages/foxreach-io-packages.yml
  title: ''
  type: Packages
  url: packages/foxreach-io-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.foxreach.io</span
- group: auth
  href: https://artifacts.apis.io/foxreach-io/security/foxreach-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foxreach-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foxreach.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.foxreach.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.foxreach.io/docs/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.foxreach.io/docs/get-started/overview
- group: operate
  title: ''
  type: Support
  url: https://support.foxreach.io/
- group: company
  title: ''
  type: Blog
  url: https://www.foxreach.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.foxreach.io/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://www.foxreach.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foxreach.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.foxreach.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foxreach.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foxreach.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foxreach
- group: agent
  title: ''
  type: MCPServer
  url: https://www.foxreach.io/product/mcp-server
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/foxreachio
- group: other
  title: ''
  type: X
  url: https://x.com/foxreach
created: '2026-12-25'
description: FoxReach is cold email software with built-in mailbox warmup, inbox rotation and deliverability monitoring, combining unlimited email accounts, lead import, templates and multi-step sequences in one platform. It exposes a REST API at api.foxreach.io authenticated with an X-API-Key header, webhooks for campaign events, and an MCP server that lets AI agents such as Claude and Cursor manage leads, campaigns and email accounts.
image: https://www.foxreach.io/opengraph-image-pwu6ef?002c32e7ad464f83
json_schemas:
- name: LeadCreate
  property_count: 13
  slug: foxreach-io-app-routers-v1-leads-lead-create
- name: LeadUpdate
  property_count: 19
  slug: foxreach-io-app-routers-v1-leads-lead-update
- name: CampaignCreateRequest
  property_count: 13
  slug: foxreach-io-campaign-create-request
- name: CampaignUpdateRequest
  property_count: 13
  slug: foxreach-io-campaign-update-request
- name: EmailAccountUpdate
  property_count: 13
  slug: foxreach-io-email-account-update
- name: LeadExportRequest
  property_count: 10
  slug: foxreach-io-lead-export-request
jsonld:
- class_count: 120
  name: Foxreach Io Context
  property_count: 398
  slug: foxreach-io-context
layout: provider
mcp_servers:
- description: ''
  name: FoxReach MCP Server
  slug: mcp-server
modified: '2026-12-25'
name: FoxReach
nav: Providers
network: true
overview: 'FoxReach publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including V1 Agency API, V1 Analytics API, V1 API Keys API, and 27 more. Tagged areas include Company, Cold Email, Email Outreach, Email Deliverability, and Sales Engagement.


  The FoxReach catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FoxReach''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: FoxReach Plans Pricing
  plan_count: 4
  slug: foxreach-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: FoxReach Rate Limits
  slug: foxreach-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: FoxReach API Rules
  rule_count: 46
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 7
  slug: foxreach-io-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.11
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 59.5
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
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FoxReach Authentication
  slug: foxreach-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FoxReach Domain Security
  slug: foxreach-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: foxreach-io-deliverability-check
  slug: foxreach-io-deliverability-check
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-deliverability-check.md
- name: foxreach-io-import-leads
  slug: foxreach-io-import-leads
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-import-leads.md
- name: foxreach-io-launch-campaign
  slug: foxreach-io-launch-campaign
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-launch-campaign.md
- name: foxreach-io-lead-finder-prospecting
  slug: foxreach-io-lead-finder-prospecting
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-lead-finder-prospecting.md
- name: foxreach-io-triage-inbox
  slug: foxreach-io-triage-inbox
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-triage-inbox.md
- name: foxreach-io-webhooks
  slug: foxreach-io-webhooks
  url: https://artifacts.apis.io/foxreach-io/skills/foxreach-io-webhooks.md
slug: foxreach-io
tags:
- Company
- Cold Email
- Email Outreach
- Email Deliverability
- Sales Engagement
- Lead Management
- MCP
website: https://foxreach.io/
---
