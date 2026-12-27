---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: LinkedMash Agentic Access
  operation_count: 26
  slug: linkedmash-com-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Read account-level and post-level LinkedIn performance metrics.
  name: LinkedMash Analytics API
  slug: linkedmash-com-analytics-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Search, count, and retrieve saved LinkedIn posts and comments.
  name: LinkedMash Bookmarks API
  slug: linkedmash-com-bookmarks-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Create, inspect, update, delete, and schedule LinkedIn post drafts.
  name: LinkedMash Drafts API
  slug: linkedmash-com-drafts-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: List labels and apply or remove them from saved posts.
  name: LinkedMash Labels API
  slug: linkedmash-com-labels-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Upload or re-host media for a LinkedIn post draft.
  name: LinkedMash Media API
  slug: linkedmash-com-media-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Inspect, cancel, and reschedule queued LinkedIn posts.
  name: LinkedMash Queue API
  slug: linkedmash-com-queue-api
- baseURL: https://api.linkedmash.com
  baseurl_source: declared
  description: Read and update the account posting schedule.
  name: LinkedMash Schedule API
  slug: linkedmash-com-schedule-api
artifact_total: 19
asyncapis:
- description: ''
  name: Linkedmash Com Webhooks
  slug: linkedmash-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/linkedmash-com/agentic-access/linkedmash-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linkedmash-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linkedmash-com/plans/linkedmash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linkedmash-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/rules/linkedmash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/linkedmash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/json-ld/linkedmash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linkedmash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/linkedmash-com/vocabulary/linkedmash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linkedmash-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linkedmash-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/asyncapi/linkedmash-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linkedmash-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/data-model/linkedmash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linkedmash-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/conventions/linkedmash-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/linkedmash-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/conventions/linkedmash-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/linkedmash-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/linkedmash-com/authentication/linkedmash-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linkedmash-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.linkedmash.com/api-versioning.md
- group: design
  href: https://artifacts.apis.io/linkedmash-com/lifecycle/linkedmash-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/linkedmash-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/errors/linkedmash-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linkedmash-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linkedmash-com/conformance/linkedmash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linkedmash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linkedmash-com/llms/linkedmash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkedmash-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkedmash-com/well-known/linkedmash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkedmash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkedmash-com/hosts/linkedmash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkedmash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linkedmash-com/vendors/linkedmash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linkedmash-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.linkedmash.com/api-docs/webhooks
- group: start
  title: ''
  type: Login
  url: https://www.linkedmash.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.linkedmash.com/changelog
- group: auth
  href: https://artifacts.apis.io/linkedmash-com/scopes/linkedmash-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/linkedmash-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/linkedmash-com/security/linkedmash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkedmash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linkedmash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.linkedmash.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.linkedmash.com/api-docs/mcp-integration
- group: docs
  title: ''
  type: APIReference
  url: https://www.linkedmash.com/linkedin-saved-posts-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.linkedmash.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.linkedmash.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.linkedmash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linkedmash.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linkedmash.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linkedmash.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkedmash.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.linkedmash.com/.well-known/agent-skills/index.json
created: '2026-11-17'
description: LinkedMash offers a platform that imports a user’s saved LinkedIn posts into a searchable library, allowing organization with labels and full‑text search. Users can export the library to Notion, Google Sheets, CSV or PDF and connect the data to AI agents such as Claude and ChatGPT. The service is used by creators, marketers, engineers and other professionals who need to manage and reuse LinkedIn content.
image: https://www.linkedmash.com/assets/og-image.png
jsonld:
- class_count: 2
  name: Linkedmash Com Context
  property_count: 7
  slug: linkedmash-com-context
layout: provider
modified: '2026-11-17'
name: LinkedMash
nav: Providers
network: true
overview: 'LinkedMash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Bookmarks API, Drafts API, and 4 more. Tagged areas include LinkedIn Integration, Content Management, Data Export, AI Integration, and Productivity.


  The LinkedMash catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LinkedMash''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
plans:
- name: LinkedMash Plans Pricing
  plan_count: 1
  slug: linkedmash-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: LinkedMash API Rules
  rule_count: 72
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 3
  slug: linkedmash-com-rules
scopes:
- name: LinkedMash Scopes
  scope_count: 7
  slug: linkedmash-com-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 67.6
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.0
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/linkedmash-com/linkedmash-com-2026-12-08T224824.png
security:
- kind: authentication
  name: LinkedMash Authentication
  slug: linkedmash-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LinkedMash Domain Security
  slug: linkedmash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: linkedmash-com-create-and-schedule-draft
  slug: linkedmash-com-create-and-schedule-draft
  url: https://artifacts.apis.io/linkedmash-com/skills/linkedmash-com-create-and-schedule-draft.md
- name: linkedmash-com-export-saved-posts
  slug: linkedmash-com-export-saved-posts
  url: https://artifacts.apis.io/linkedmash-com/skills/linkedmash-com-export-saved-posts.md
- name: linkedmash-com-manage-labels
  slug: linkedmash-com-manage-labels
  url: https://artifacts.apis.io/linkedmash-com/skills/linkedmash-com-manage-labels.md
- name: linkedmash-com-reschedule-queue-post
  slug: linkedmash-com-reschedule-queue-post
  url: https://artifacts.apis.io/linkedmash-com/skills/linkedmash-com-reschedule-queue-post.md
slug: linkedmash-com
tags:
- LinkedIn Integration
- Content Management
- Data Export
- AI Integration
- Productivity
website: https://www.linkedmash.com/
---
