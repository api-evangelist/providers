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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: Cloudpepper Agentic Access
  operation_count: 53
  slug: cloudpepper-io-agentic-access
  summary_line: 53 operations · 32 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Backup Providers API from Cloudpepper — 3 operation(s) for backup providers.
  name: Cloudpepper Backup Providers API
  slug: cloudpepper-io-backup-providers-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Backup Schedules API from Cloudpepper — 2 operation(s) for backup schedules.
  name: Cloudpepper Backup Schedules API
  slug: cloudpepper-io-backup-schedules-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Backups API from Cloudpepper — 3 operation(s) for backups.
  name: Cloudpepper Backups API
  slug: cloudpepper-io-backups-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Billing API from Cloudpepper — 1 operation(s) for billing.
  name: Cloudpepper Billing API
  slug: cloudpepper-io-billing-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Instance Logs API from Cloudpepper — 1 operation(s) for instance logs.
  name: Cloudpepper Instance Logs API
  slug: cloudpepper-io-instance-logs-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Instance Modules API from Cloudpepper — 3 operation(s) for instance modules.
  name: Cloudpepper Instance Modules API
  slug: cloudpepper-io-instance-modules-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Instance Templates API from Cloudpepper — 3 operation(s) for instance templates.
  name: Cloudpepper Instance Templates API
  slug: cloudpepper-io-instance-templates-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Odoo Instances API from Cloudpepper — 9 operation(s) for odoo instances.
  name: Cloudpepper Odoo Instances API
  slug: cloudpepper-io-odoo-instances-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Query Insights API from Cloudpepper — 6 operation(s) for query insights.
  name: Cloudpepper Query Insights API
  slug: cloudpepper-io-query-insights-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Server Info API from Cloudpepper — 6 operation(s) for server info.
  name: Cloudpepper Server Info API
  slug: cloudpepper-io-server-info-api
- baseURL: https://api.cloudpepper.io
  baseurl_source: declared
  description: The Users API from Cloudpepper — 3 operation(s) for users.
  name: Cloudpepper Users API
  slug: cloudpepper-io-users-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/capabilities/cloudpepper-io-capability-edges.yml
  title: Cloudpepper Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudpepper-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudpepper-io/agentic-access/cloudpepper-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudpepper-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cloudpepper-io/rate-limits/cloudpepper-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudpepper-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudpepper-io/plans/cloudpepper-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudpepper-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/rules/cloudpepper-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudpepper-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/json-ld/cloudpepper-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudpepper-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/vocabulary/cloudpepper-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cloudpepper-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cloudpepper-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/data-model/cloudpepper-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudpepper-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cloudpepper-io/changelog/cloudpepper-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudpepper-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/conventions/cloudpepper-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudpepper-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cloudpepper-io/lifecycle/cloudpepper-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloudpepper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/lifecycle/cloudpepper-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudpepper-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/errors/cloudpepper-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudpepper-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudpepper-io/conformance/cloudpepper-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudpepper-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/overlays/cloudpepper-io-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudpepper-io-operationids-overlay.yaml
- group: build
  href: https://artifacts.apis.io/cloudpepper-io/mcp/cloudpepper-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cloudpepper-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cloudpepper-io/mcp/cloudpepper-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudpepper-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudpepper-io/well-known/cloudpepper-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudpepper-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/hosts/cloudpepper-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudpepper-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudpepper-io/integrations/cloudpepper-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudpepper-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/vendors/cloudpepper-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudpepper-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudpepper-io/authentication/cloudpepper-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudpepper-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudpepper-io/security/cloudpepper-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudpepper-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudpepper.io/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudpepper.io/docs/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.cloudpepper.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://api.cloudpepper.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudpepper.io/docs/start-here/getting-started-guide/
- group: company
  title: ''
  type: Blog
  url: https://cloudpepper.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloudpepper.io/updates/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudpepper.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://cloudpepper.io/contact/
- group: operate
  title: ''
  type: Forum
  url: https://community.cloudpepper.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudpepper
- group: start
  title: ''
  type: SignUp
  url: https://my.cloudpepper.io/register
- group: start
  title: ''
  type: Login
  url: https://my.cloudpepper.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudpepper.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudpepper.io/privacy-policy/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://cloudpepper.io/sla/
- group: other
  title: ''
  type: X
  url: https://x.com/Cloudpepper_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cloudpepper
- group: commercial
  href: https://artifacts.apis.io/cloudpepper-io/terms/cloudpepper-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudpepper-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/privacy/cloudpepper-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudpepper-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudpepper-io/eligibility/cloudpepper-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudpepper-io-eligibility.yml
created: '2026-11-04'
description: Cloudpepper (Cloudpepper BV, Belgium) is an Odoo hosting platform and cloud control panel that runs managed Odoo instances on any cloud, either the customer's own servers or Cloudpepper's. It automates deploys (Git-based), backups, staging, monitoring, updates and disaster recovery for Odoo partners and businesses, offers a white-label panel for partners, and exposes a REST API (api.cloudpepper.io) and a remote MCP server (mcp.cloudpepper.io) for managing servers, Odoo instances, backups and deployments.
image: https://cloudpepper.io/apple-touch-icon.png
json_schemas:
- name: Backup
  property_count: 6
  slug: cloudpepper-io-backup
- name: Instance
  property_count: 8
  slug: cloudpepper-io-instance
- name: Module
  property_count: 4
  slug: cloudpepper-io-module
- name: Quota
  property_count: 2
  slug: cloudpepper-io-quota
- name: User
  property_count: 6
  slug: cloudpepper-io-user
jsonld:
- class_count: 8
  name: Cloudpepper Io Context
  property_count: 30
  slug: cloudpepper-io-context
layout: provider
mcp_servers:
- description: Cloudpepper hosts a remote MCP server at https://mcp.cloudpepper.io that lets Claude, Claude Code, Codex and other MCP clients run Odoo hosting (servers, instances, backups, modules, domains) and read
  name: Cloudpepper MCP server
  slug: cloudpepper-mcp-server
modified: '2026-11-04'
name: Cloudpepper
nav: Providers
network: true
overview: 'Cloudpepper publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Backup Providers API, Backup Schedules API, Backups API, and 8 more. Tagged areas include Company, Odoo, Hosting, Cloud Control Panel, and ERP.


  The Cloudpepper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudpepper''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Cloudpepper Plans Pricing
  plan_count: 4
  slug: cloudpepper-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Cloudpepper Rate Limits
  slug: cloudpepper-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Cloudpepper API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: cloudpepper-io-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.84
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Cloudpepper Authentication
  slug: cloudpepper-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cloudpepper Domain Security
  slug: cloudpepper-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: schedule-automated-backups
  slug: cloudpepper-io-schedule-automated-backups
  url: https://artifacts.apis.io/cloudpepper-io/skills/cloudpepper-io-schedule-automated-backups.md
slug: cloudpepper-io
tags:
- Company
- Odoo
- Hosting
- Cloud Control Panel
- ERP
- Managed Hosting
- DevOps
- Backups
- MCP
website: https://cloudpepper.io/
---
