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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Storelift Agentic Access
  operation_count: 69
  slug: storelift-net-agentic-access
  summary_line: 69 operations · 2 acting
api_count: 1
apis:
- baseURL: https://storelift.net/v1
  baseurl_source: declared
  description: The key's own plan, scopes and usage. Reading them uses no credits.
  name: Storelift Account API
  slug: storelift-net-account-api
- baseURL: https://storelift.net/v1
  baseurl_source: declared
  description: 'Writes, in two steps: preview, then confirm.'
  name: Storelift Actions API
  slug: storelift-net-actions-api
- baseURL: https://storelift.net/v1
  baseurl_source: declared
  description: The apps this workspace tracks.
  name: Storelift Apps API
  slug: storelift-net-apps-api
- baseURL: https://storelift.net/v1
  baseurl_source: declared
  description: Revenue, subscriptions, funnel, pricing and Apple Ads for each tracked app.
  name: Storelift Growth API
  slug: storelift-net-growth-api
- baseURL: https://storelift.net/v1
  baseurl_source: declared
  description: Any app or market the Storelift network measures. Opens with purchased API credits (500 Hive requests a day, paid from that balance) or with Hive Explorer (10,000 a day). Keyword gap, keyword research
  name: Storelift Hive API
  slug: storelift-net-hive-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/storelift-net/agentic-access/storelift-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storelift-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/storelift-net/plans/storelift-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storelift-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storelift-net/rules/storelift-net-rules.yml
  title: ''
  type: Spectral
  url: rules/storelift-net-rules.yml
- group: design
  href: https://artifacts.apis.io/storelift-net/json-ld/storelift-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storelift-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/storelift-net/vocabulary/storelift-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storelift-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/storelift-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/storelift-net/data-model/storelift-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storelift-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://storelift.net/trust/
- group: design
  href: https://artifacts.apis.io/storelift-net/errors/storelift-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/storelift-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/storelift-net/conformance/storelift-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storelift-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storelift-net/llms/storelift-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storelift-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/storelift-net/well-known/storelift-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/storelift-net-security.txt
- group: agent
  href: https://artifacts.apis.io/storelift-net/well-known/storelift-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storelift-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/storelift-net/hosts/storelift-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storelift-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/storelift-net/vendors/storelift-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storelift-net-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://storelift.net/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storelift.net/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://storelift.net/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storelift.net/privacy
- group: start
  title: ''
  type: Login
  url: https://storelift.net/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://storelift.net/changelog/
- group: auth
  href: https://artifacts.apis.io/storelift-net/authentication/storelift-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storelift-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/storelift-net/security/storelift-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/storelift-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/storelift-net/security/storelift-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storelift-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storelift.net/
- group: docs
  title: ''
  type: Documentation
  url: https://storelift.net/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://storelift.net/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://storelift.net/guide/
- group: operate
  title: ''
  type: Support
  url: https://storelift.net/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://storelift.net/pricing
created: '2026-11-26'
description: Storelift provides a free ASO rank tracking platform for App Store and Google Play, offering keyword research, competitor analysis, and store listing tools. Their AI-powered features generate answers from app data, draft keywords and listings, and integrate with Hive API for developers. Targeted at indie developers, studios, agencies, and enterprises, Storelift aims to simplify app store optimization with both organic and paid campaign management, accessible via web, iPhone app, and Chrome extension.
image: https://storelift.net/og-en-v3.png
json_schemas:
- name: HiveKeywordMetricHistory
  property_count: 13
  slug: storelift-net-hive-keyword-metric-history
- name: HiveKeywordMetrics
  property_count: 9
  slug: storelift-net-hive-keyword-metrics
- name: HiveMeta
  property_count: 16
  slug: storelift-net-hive-meta
- name: ListingExtras
  property_count: 8
  slug: storelift-net-listing-extras
jsonld:
- class_count: 8
  name: Storelift Net Context
  property_count: 53
  slug: storelift-net-context
layout: provider
modified: '2026-11-26'
name: Storelift
nav: Providers
network: true
overview: 'Storelift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Actions API, Apps API, and 2 more. Tagged areas include ASO, Keyword Tracking, App Intelligence, Apple Ads Management, and Chrome Extension.


  The Storelift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Storelift''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 23 more developer resources.'
plans:
- name: Storelift Plans Pricing
  plan_count: 4
  slug: storelift-net-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Storelift API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: storelift-net-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 45.9
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Storelift Authentication
  slug: storelift-net-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Storelift Domain Security
  slug: storelift-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Storelift Vulnerability Disclosure
  slug: storelift-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: storelift-net-action-workflow
  slug: storelift-net-action-workflow
  url: https://artifacts.apis.io/storelift-net/skills/storelift-net-action-workflow.md
- name: storelift-net-app-keywords
  slug: storelift-net-app-keywords
  url: https://artifacts.apis.io/storelift-net/skills/storelift-net-app-keywords.md
- name: storelift-net-hive-find-app-details
  slug: storelift-net-hive-find-app-details
  url: https://artifacts.apis.io/storelift-net/skills/storelift-net-hive-find-app-details.md
slug: storelift-net
tags:
- ASO
- Keyword Tracking
- App Intelligence
- Apple Ads Management
- Chrome Extension
- iPhone App
website: https://storelift.net/
---
