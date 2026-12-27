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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Watchgoose Agentic Access
  operation_count: 22
  slug: watchgoose-com-agentic-access
  summary_line: 22 operations · 8 acting
api_count: 1
apis:
- baseURL: https://watchgoose.com
  baseurl_source: declared
  description: Manage checks and inspect their recent activity.
  name: Watchgoose Management API v3 API
  slug: watchgoose-com-management-api-v3-api
- baseURL: https://watchgoose.com
  baseurl_source: declared
  description: Submit success, failure, start, log, or exit-status signals.
  name: Watchgoose Pinging API
  slug: watchgoose-com-pinging-api-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/watchgoose-com/capabilities/watchgoose-com-capability-edges.yml
  title: Watchgoose Business Capability Map
  type: CapabilityMap
  url: capabilities/watchgoose-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/watchgoose-com/agentic-access/watchgoose-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/watchgoose-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/watchgoose-com/plans/watchgoose-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/watchgoose-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/watchgoose-com/rules/watchgoose-com-rules.yml
  title: ''
  type: Spectral
  url: rules/watchgoose-com-rules.yml
- group: design
  href: https://artifacts.apis.io/watchgoose-com/json-ld/watchgoose-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/watchgoose-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/watchgoose-com/vocabulary/watchgoose-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/watchgoose-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/watchgoose-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/watchgoose-com/data-model/watchgoose-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/watchgoose-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/watchgoose-com/authentication/watchgoose-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/watchgoose-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/watchgoose-com/errors/watchgoose-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/watchgoose-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/watchgoose-com/conformance/watchgoose-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/watchgoose-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/watchgoose-com/llms/watchgoose-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/watchgoose-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/watchgoose-com/mcp/watchgoose-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/watchgoose-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/watchgoose-com/well-known/watchgoose-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/watchgoose-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/watchgoose-com/hosts/watchgoose-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/watchgoose-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/watchgoose-com/vendors/watchgoose-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/watchgoose-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/watchgoose-com/packages/watchgoose-com-packages.yml
  title: ''
  type: SDKs
  url: packages/watchgoose-com-packages.yml
- group: build
  href: https://artifacts.apis.io/watchgoose-com/packages/watchgoose-com-packages.yml
  title: ''
  type: Packages
  url: packages/watchgoose-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://watchgoose.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://watchgoose.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://watchgoose.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://watchgoose.com/accounts/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bartekrutkowski
- group: docs
  title: ''
  type: Documentation
  url: https://watchgoose.com/docs/
- group: auth
  href: https://artifacts.apis.io/watchgoose-com/security/watchgoose-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watchgoose-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://watchgoose.com/
created: '2026-11-28'
description: Watchgoose provides cron job, backup, queue and script monitoring with automated alerts via email, Slack, PagerDuty and webhooks. It offers a free tier with up to ten checks, open‑source support, European hosting, and a profit‑donation pledge to open‑source projects. Users can configure schedules, grace periods and receive status pages for their monitored jobs.
image: https://watchgoose.com/static/img/watchgoose-social.png
json_schemas:
- name: ApiKeyBody
  property_count: 1
  slug: watchgoose-com-api-key-body
- name: ChannelList
  property_count: 1
  slug: watchgoose-com-channel-list
- name: CheckList
  property_count: 1
  slug: watchgoose-com-check-list
- name: Check
  property_count: 33
  slug: watchgoose-com-check
- name: CheckWrite
  property_count: 22
  slug: watchgoose-com-check-write
- name: FlipList
  property_count: 1
  slug: watchgoose-com-flip-list
jsonld:
- class_count: 13
  name: Watchgoose Com Context
  property_count: 60
  slug: watchgoose-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.watchgoose.com.
  name: Watchgoose MCP Server
  slug: watchgoose-com-mcp-yml
modified: '2026-11-28'
name: Watchgoose
nav: Providers
network: true
overview: 'Watchgoose publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Management API v3 API and Pinging API. Tagged areas include Cron Monitoring, Backup Monitoring, and Scheduled Tasks.


  The Watchgoose catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Watchgoose''s developer surface includes authentication, pricing, documentation, and 23 more developer resources.'
plans:
- name: Watchgoose Plans Pricing
  plan_count: 4
  slug: watchgoose-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Watchgoose API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: watchgoose-com-rules
score:
  band: developing
  composite: 48.6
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
    base: 48.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Watchgoose Authentication
  slug: watchgoose-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Watchgoose Domain Security
  slug: watchgoose-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: watchgoose-com-create-and-get-check
  slug: watchgoose-com-create-and-get-check
  url: https://artifacts.apis.io/watchgoose-com/skills/watchgoose-com-create-and-get-check.md
slug: watchgoose-com
tags:
- Cron Monitoring
- Backup Monitoring
- Scheduled Tasks
website: https://watchgoose.com/
---
