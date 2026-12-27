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
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Coldreach Agentic Access
  operation_count: 13
  slug: coldreach-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Account lookup and exclusion
  name: Coldreach Accounts API
  slug: coldreach-accounts-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Organization-level analytics
  name: Coldreach Analytics API
  slug: coldreach-analytics-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Sequence assignment actions
  name: Coldreach Assignments API
  slug: coldreach-assignments-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Verify your API key
  name: Coldreach Authentication API
  slug: coldreach-authentication-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Campaign targeting, qualified accounts, sequences, and contacts
  name: Coldreach Campaigns API
  slug: coldreach-campaigns-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Job opening search
  name: Coldreach Jobs API
  slug: coldreach-jobs-api
- baseURL: https://api.coldreach.ai
  baseurl_source: declared
  description: Low-level operations for external callers providing their own messaging content
  name: Coldreach Raw Operations API
  slug: coldreach-raw-operations-api
artifact_total: 14
asyncapis:
- description: ''
  name: Coldreach Webhooks
  slug: coldreach-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/coldreach/agentic-access/coldreach-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coldreach-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/coldreach/plans/coldreach-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coldreach-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coldreach/rules/coldreach-rules.yml
  title: ''
  type: Spectral
  url: rules/coldreach-rules.yml
- group: design
  href: https://artifacts.apis.io/coldreach/json-ld/coldreach-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coldreach-context.jsonld
- group: design
  href: https://artifacts.apis.io/coldreach/vocabulary/coldreach-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coldreach-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coldreach/asyncapi/coldreach-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coldreach-webhooks.yml
- group: design
  href: https://artifacts.apis.io/coldreach/data-model/coldreach-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coldreach-data-model.yml
- group: operate
  href: https://artifacts.apis.io/coldreach/changelog/coldreach-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coldreach-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coldreach/authentication/coldreach-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coldreach-authentication.yml
- group: design
  href: https://artifacts.apis.io/coldreach/errors/coldreach-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coldreach-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coldreach/conformance/coldreach-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coldreach-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coldreach/llms/coldreach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coldreach-llms.txt
- group: agent
  href: https://artifacts.apis.io/coldreach/well-known/coldreach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coldreach-well-known.yml
- group: other
  href: https://artifacts.apis.io/coldreach/hosts/coldreach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coldreach-hosts.yml
- group: other
  href: https://artifacts.apis.io/coldreach/vendors/coldreach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coldreach-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coldreach.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://coldreach.ai/security/information-security-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coldreach.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://coldreach.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.coldreach.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://coldreach.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.coldreach.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.coldreach.ai/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coldreach.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coldreach
- group: auth
  href: https://artifacts.apis.io/coldreach/security/coldreach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coldreach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coldreach.ai/
created: '2026-12-14'
description: Coldreach AI provides an AI‑driven sales development platform that identifies ready‑to‑buy leads from real‑time signals, researches each prospect, and automates outreach to secure replies. The service acts as a virtual sales representative, scaling outbound efforts with one AI employee per campaign. It aims to streamline lead generation and meeting booking for B2B companies.
image: https://framerusercontent.com/assets/a6qSdaTviryZBsnnnTZgEQkKJrc.png
jsonld:
- class_count: 10
  name: Coldreach Context
  property_count: 51
  slug: coldreach-context
layout: provider
modified: '2026-12-14'
name: Coldreach
nav: Providers
network: true
overview: 'Coldreach publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Analytics API, Assignments API, and 4 more. Tagged areas include Company, Artificial Intelligence, Sales, Lead Generation, and Outbound.


  The Coldreach catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Coldreach''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Coldreach Plans Pricing
  plan_count: 3
  slug: coldreach-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Coldreach API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: coldreach-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 49.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Coldreach Authentication
  slug: coldreach-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coldreach Domain Security
  slug: coldreach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coldreach
tags:
- Company
- Artificial Intelligence
- Sales
- Lead Generation
- Outbound
website: https://coldreach.ai/
---
