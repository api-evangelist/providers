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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: LaunchDistro provides an AI‑powered MCP server for directory submissions, integrating with Claude, Cursor and other AI tools.
  name: LaunchDistro MCP API
  slug: launchdistro-mcp-api
- description: 'LaunchDistro API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LaunchDistro API
  slug: launchdistro-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/launchdistro-com/plans/launchdistro-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launchdistro-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/launchdistro-com/rules/launchdistro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/launchdistro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/launchdistro-com/json-ld/launchdistro-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launchdistro-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/launchdistro-com/vocabulary/launchdistro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launchdistro-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/launchdistro-com/data-model/launchdistro-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launchdistro-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/launchdistro-com/authentication/launchdistro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launchdistro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/launchdistro-com/conformance/launchdistro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launchdistro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/launchdistro-com/llms/launchdistro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launchdistro-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/launchdistro-com/well-known/launchdistro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launchdistro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/launchdistro-com/hosts/launchdistro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launchdistro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/launchdistro-com/vendors/launchdistro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/launchdistro-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launchdistro.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launchdistro.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://launchdistro.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://launchdistro.com/docs
- group: company
  title: ''
  type: Blog
  url: https://launchdistro.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://launchdistro.com/docs/setup
- group: auth
  href: https://artifacts.apis.io/launchdistro-com/security/launchdistro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launchdistro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launchdistro.com/
coverage:
  checked: '2026-11-15'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://launchdistro.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: LaunchDistro provides an AI‑powered MCP server that automates directory submissions for startups. It integrates with Claude, Cursor, and other AI tools to fill out forms, handle CAPTCHAs, and verify backlinks across dozens of high‑authority web directories. The service offers a free tier with ten submissions and paid plans for higher volume, aiming to boost SEO and visibility for early‑stage companies.
image: https://launchdistro.com/og.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: launchdistro-com-post-api-mcp-request
jsonld:
- class_count: 1
  name: Launchdistro Com Context
  property_count: 3
  slug: launchdistro-com-context
layout: provider
modified: '2026-11-14'
name: LaunchDistro
nav: Providers
network: true
overview: 'LaunchDistro is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Startups, SEO, and Automation.


  The LaunchDistro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LaunchDistro''s developer surface includes authentication, pricing, documentation, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: LaunchDistro Plans Pricing
  plan_count: 3
  slug: launchdistro-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: LaunchDistro API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: launchdistro-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 32.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launchdistro-com/launchdistro-com-2026-12-08T224012.png
security:
- kind: authentication
  name: LaunchDistro Authentication
  slug: launchdistro-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LaunchDistro Domain Security
  slug: launchdistro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: launchdistro-com
tags:
- Company
- Artificial Intelligence
- Startups
- SEO
- Automation
website: https://launchdistro.com/
---
