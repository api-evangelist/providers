---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Link Crypt API as documented publicly: 29 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Link Crypt API
  slug: getlinkcrypt-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/getlinkcrypt-com/plans/getlinkcrypt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getlinkcrypt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getlinkcrypt-com/rules/getlinkcrypt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getlinkcrypt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getlinkcrypt-com/json-ld/getlinkcrypt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getlinkcrypt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getlinkcrypt-com/vocabulary/getlinkcrypt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getlinkcrypt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getlinkcrypt-com/data-model/getlinkcrypt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getlinkcrypt-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/getlinkcrypt-com/authentication/getlinkcrypt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getlinkcrypt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getlinkcrypt-com/conformance/getlinkcrypt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getlinkcrypt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getlinkcrypt-com/llms/getlinkcrypt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getlinkcrypt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getlinkcrypt-com/hosts/getlinkcrypt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getlinkcrypt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getlinkcrypt-com/vendors/getlinkcrypt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getlinkcrypt-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getlinkcrypt-com/security/getlinkcrypt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getlinkcrypt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getlinkcrypt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getlinkcrypt.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://getlinkcrypt.com/onboarding
- group: commercial
  title: ''
  type: Pricing
  url: https://getlinkcrypt.com/subscription
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getlinkcrypt.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://getlinkcrypt.com/help
coverage:
  checked: '2026-11-10'
  detail: API reference page is a JavaScript‑rendered SPA with no static OpenAPI spec.
  evidence:
  - status: 200
    url: https://getlinkcrypt.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-09'
description: Link Crypt is the URL layer of an AI second brain, enabling capture, auto‑tagging, and retrieval of bookmarks via a REST API. It integrates with Chrome, iOS share sheet, Claude Code, ChatGPT Actions, Obsidian, and other agents, offering AI‑enhanced organization and search across millions of links.
json_schemas:
- name: PatchApiV1LinksIdRequest
  property_count: 4
  slug: getlinkcrypt-com-patch-api-v1-links-id-request
- name: PostAnalyzeDigestRequest
  property_count: 2
  slug: getlinkcrypt-com-post-analyze-digest-request
- name: PostApiV1AnalyzeDigestRequest
  property_count: 2
  slug: getlinkcrypt-com-post-api-v1-analyze-digest-request
- name: PostApiV1LinksRequest
  property_count: 4
  slug: getlinkcrypt-com-post-api-v1-links-request
- name: PostApiV1TagsRequest
  property_count: 2
  slug: getlinkcrypt-com-post-api-v1-tags-request
- name: PostLinksRequest
  property_count: 4
  slug: getlinkcrypt-com-post-links-request
jsonld:
- class_count: 15
  name: Getlinkcrypt Com Context
  property_count: 11
  slug: getlinkcrypt-com-context
layout: provider
modified: '2026-11-09'
name: Link Crypt
nav: Providers
network: true
overview: 'Link Crypt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Bookmarking, Knowledge Management, Productivity, and Link Crypt.


  The Link Crypt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Link Crypt''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 12 more developer resources.'
plans:
- name: Link Crypt Plans Pricing
  plan_count: 2
  slug: getlinkcrypt-com-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Link Crypt API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: getlinkcrypt-com-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 31.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 8.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 37.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getlinkcrypt-com/getlinkcrypt-com-2026-12-08T212116.png
security:
- kind: authentication
  name: Link Crypt Authentication
  slug: getlinkcrypt-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Link Crypt Domain Security
  slug: getlinkcrypt-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: getlinkcrypt-com
tags:
- Artificial Intelligence
- Bookmarking
- Knowledge Management
- Productivity
- Link Crypt
website: https://getlinkcrypt.com/
---
