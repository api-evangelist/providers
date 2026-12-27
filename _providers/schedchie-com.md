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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Schedchie Agentic Access
  operation_count: 25
  slug: schedchie-com-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Account and workspace analytics. Permission group `analytics`.
  name: Schedchie Analytics API
  slug: schedchie-com-analytics-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Posts waiting for the workspace owner. Permission group `team`.
  name: Schedchie Approvals API
  slug: schedchie-com-approvals-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Upload links, upload status and imports by URL. Permission group `media`.
  name: Schedchie Media API
  slug: schedchie-com-media-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Workspace members, read only in v1. Permission group `team`.
  name: Schedchie Members API
  slug: schedchie-com-members-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Notes in the library. Permission group `library`.
  name: Schedchie Notes API
  slug: schedchie-com-notes-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: Scheduled and published posts. Permission group `posts`.
  name: Schedchie Posts API
  slug: schedchie-com-posts-api
- baseURL: https://api.schedchie.com/v1
  baseurl_source: declared
  description: The key's own workspace and its connected social accounts.
  name: Schedchie Workspace API
  slug: schedchie-com-workspace-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/schedchie-com/capabilities/schedchie-com-capability-edges.yml
  title: Schedchie Business Capability Map
  type: CapabilityMap
  url: capabilities/schedchie-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/schedchie-com/agentic-access/schedchie-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schedchie-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/schedchie-com/plans/schedchie-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schedchie-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/rules/schedchie-com-rules.yml
  title: ''
  type: Spectral
  url: rules/schedchie-com-rules.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/json-ld/schedchie-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schedchie-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/schedchie-com/vocabulary/schedchie-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schedchie-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/schedchie-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/data-model/schedchie-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schedchie-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/schedchie-com/cli/schedchie-com-cli.yml
  title: ''
  type: CLI
  url: cli/schedchie-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/schedchie-com/changelog/schedchie-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/schedchie-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/conventions/schedchie-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/schedchie-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/conventions/schedchie-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schedchie-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/errors/schedchie-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schedchie-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schedchie-com/conformance/schedchie-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schedchie-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schedchie-com/llms/schedchie-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schedchie-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/schedchie-com/well-known/schedchie-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schedchie-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/schedchie-com/hosts/schedchie-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schedchie-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/schedchie-com/vendors/schedchie-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schedchie-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/schedchie-com/packages/schedchie-com-packages.yml
  title: ''
  type: SDKs
  url: packages/schedchie-com-packages.yml
- group: build
  href: https://artifacts.apis.io/schedchie-com/packages/schedchie-com-packages.yml
  title: ''
  type: Packages
  url: packages/schedchie-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.schedchie.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.schedchie.com/help
- group: operate
  title: ''
  type: StatusPage
  url: https://www.schedchie.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.schedchie.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.schedchie.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.schedchie.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.schedchie.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.schedchie.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.schedchie.com/help/connect-an-ai-assistant
- group: docs
  title: ''
  type: APIReference
  url: https://www.schedchie.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schedchie
- group: auth
  href: https://artifacts.apis.io/schedchie-com/authentication/schedchie-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schedchie-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/schedchie-com/security/schedchie-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schedchie-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schedchie.com/
created: '2026-11-23'
description: Schedchie provides a social media scheduling platform offering the cheapest plans per account, starting at €9.99 per month for up to 300 accounts across 20 platforms. It includes unlimited scheduling options, team collaboration tools, and an MCP server for AI assistant integration. Founded in 2024, Schedchie aims to simplify multi‑platform posting with transparent pricing and extensive platform support.
image: https://www.schedchie.com/og-schedchie-1200x630.png
json_schemas:
- name: AccountAnalytics
  property_count: 14
  slug: schedchie-com-account-analytics
- name: CreatePost
  property_count: 6
  slug: schedchie-com-create-post
- name: Me
  property_count: 7
  slug: schedchie-com-me
- name: Note
  property_count: 16
  slug: schedchie-com-note
- name: ScheduledPost
  property_count: 9
  slug: schedchie-com-scheduled-post
- name: UpdateNote
  property_count: 13
  slug: schedchie-com-update-note
jsonld:
- class_count: 41
  name: Schedchie Com Context
  property_count: 127
  slug: schedchie-com-context
layout: provider
modified: '2026-11-23'
name: Schedchie
nav: Providers
network: true
overview: 'Schedchie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Approvals API, Media API, and 4 more. Tagged areas include Social Media, Scheduling, Software-as-a-Service, Marketing, and Automation.


  The Schedchie catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schedchie''s developer surface includes CLI, changelog, support, pricing, engineering blog, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: Schedchie Plans Pricing
  plan_count: 2
  slug: schedchie-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Schedchie API Rules
  rule_count: 74
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 8
  slug: schedchie-com-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.28
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Schedchie Authentication
  slug: schedchie-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Schedchie Domain Security
  slug: schedchie-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: schedchie-com-approvals-process
  slug: schedchie-com-approvals-process
  url: https://artifacts.apis.io/schedchie-com/skills/schedchie-com-approvals-process.md
- name: schedchie-com-media-upload
  slug: schedchie-com-media-upload
  url: https://artifacts.apis.io/schedchie-com/skills/schedchie-com-media-upload.md
- name: schedchie-com-schedule-and-retrieve-post
  slug: schedchie-com-schedule-and-retrieve-post
  url: https://artifacts.apis.io/schedchie-com/skills/schedchie-com-schedule-and-retrieve-post.md
slug: schedchie-com
tags:
- Social Media
- Scheduling
- Software-as-a-Service
- Marketing
- Automation
website: https://schedchie.com/
---
