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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 3
  name: WitWiki Agentic Access
  operation_count: 100
  slug: witwiki-app-agentic-access
  summary_line: 100 operations · 50 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Admin API from WitWiki, for admin.
  name: WitWiki Admin API
  slug: witwiki-app-admin-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The API Keys API from WitWiki, for api keys.
  name: WitWiki API Keys API
  slug: witwiki-app-api-keys-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Audit API from WitWiki, for audit.
  name: WitWiki Audit API
  slug: witwiki-app-audit-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Auth API from WitWiki, for auth.
  name: WitWiki Auth API
  slug: witwiki-app-auth-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Billing API from WitWiki, for billing.
  name: WitWiki Billing API
  slug: witwiki-app-billing-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Connections API from WitWiki, for connections.
  name: WitWiki Connections API
  slug: witwiki-app-connections-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Features API from WitWiki, for features.
  name: WitWiki Features API
  slug: witwiki-app-features-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Feedback API from WitWiki, for feedback.
  name: WitWiki Feedback API
  slug: witwiki-app-feedback-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Imports API from WitWiki, for imports.
  name: WitWiki Imports API
  slug: witwiki-app-imports-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Ingest API from WitWiki, for ingest.
  name: WitWiki Ingest API
  slug: witwiki-app-ingest-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Invites API from WitWiki, for invites.
  name: WitWiki Invites API
  slug: witwiki-app-invites-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Log API from WitWiki, for log.
  name: WitWiki Log API
  slug: witwiki-app-log-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Members API from WitWiki, for members.
  name: WitWiki Members API
  slug: witwiki-app-members-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The OAuth API from WitWiki, for oauth.
  name: WitWiki OAuth API
  slug: witwiki-app-oauth-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Org API from WitWiki, for org.
  name: WitWiki Org API
  slug: witwiki-app-org-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Projects API from WitWiki, for projects.
  name: WitWiki Projects API
  slug: witwiki-app-projects-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Search API from WitWiki, for search.
  name: WitWiki Search API
  slug: witwiki-app-search-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Sources API from WitWiki, for sources.
  name: WitWiki Sources API
  slug: witwiki-app-sources-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The System API from WitWiki, for system.
  name: WitWiki System API
  slug: witwiki-app-system-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Transfers API from WitWiki, for transfers.
  name: WitWiki Transfers API
  slug: witwiki-app-transfers-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Versions API from WitWiki, for versions.
  name: WitWiki Versions API
  slug: witwiki-app-versions-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Webhooks API from WitWiki, for webhooks.
  name: WitWiki Webhooks API
  slug: witwiki-app-webhooks-api
- baseURL: https://api.witwiki.app
  baseurl_source: declared
  description: The Wiki API from WitWiki, for wiki.
  name: WitWiki Wiki API
  slug: witwiki-app-wiki-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/witwiki-app/capabilities/witwiki-app-capability-edges.yml
  title: WitWiki Business Capability Map
  type: CapabilityMap
  url: capabilities/witwiki-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/witwiki-app/agentic-access/witwiki-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/witwiki-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/witwiki-app/plans/witwiki-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/witwiki-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/witwiki-app/rules/witwiki-app-rules.yml
  title: ''
  type: Spectral
  url: rules/witwiki-app-rules.yml
- group: design
  href: https://artifacts.apis.io/witwiki-app/json-ld/witwiki-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/witwiki-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/witwiki-app/vocabulary/witwiki-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/witwiki-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/witwiki-app/data-model/witwiki-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/witwiki-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/witwiki-app/errors/witwiki-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/witwiki-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/witwiki-app/conformance/witwiki-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/witwiki-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/witwiki-app/llms/witwiki-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/witwiki-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/witwiki-app/well-known/witwiki-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/witwiki-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/witwiki-app/hosts/witwiki-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/witwiki-app-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://witwiki.app/register
- group: auth
  href: https://artifacts.apis.io/witwiki-app/authentication/witwiki-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/witwiki-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/witwiki-app/security/witwiki-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/witwiki-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://witwiki.app/
created: '2026-11-28'
description: WitWiki provides a collaborative wiki platform designed for AI coding agents. Teams can connect agents like Claude, Cursor, or Codex to a shared knowledge base where every edit is attributed to an agent and versioned. The service offers free permanent seats, tiered paid plans, and fine-grained role-based access controls. It includes built‑in authentication with short‑lived access tokens, refresh tokens, and optional two‑factor authentication. Documentation covers getting started, API reference, pricing, and team management.
image: https://witwiki.app/opengraph-image
json_schemas:
- name: ImportJob
  property_count: 14
  slug: witwiki-app-import-job
- name: ImportReport
  property_count: 13
  slug: witwiki-app-import-report
- name: PageFeedback
  property_count: 4
  slug: witwiki-app-page-feedback
- name: PageFeedbackSummary
  property_count: 5
  slug: witwiki-app-page-feedback-summary
- name: Source
  property_count: 9
  slug: witwiki-app-source
- name: Suggestion
  property_count: 4
  slug: witwiki-app-suggestion
jsonld:
- class_count: 24
  name: Witwiki App Context
  property_count: 75
  slug: witwiki-app-context
layout: provider
modified: '2026-11-28'
name: WitWiki
nav: Providers
network: true
overview: 'WitWiki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Admin API, API Keys API, Audit API, and 20 more. Tagged areas include Wiki, Coding Agents, Version Control, Team pricing, and Enterprise.


  The WitWiki catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WitWiki''s developer surface includes signup flow, authentication, and 14 more developer resources.'
plans:
- name: WitWiki Plans Pricing
  plan_count: 4
  slug: witwiki-app-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: WitWiki API Rules
  rule_count: 40
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 9
  slug: witwiki-app-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: WitWiki Authentication
  slug: witwiki-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WitWiki Domain Security
  slug: witwiki-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: witwiki-app
tags:
- Wiki
- Coding Agents
- Version Control
- Team pricing
- Enterprise
website: https://witwiki.app/
---
