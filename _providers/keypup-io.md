---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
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
api_count: 1
apis:
- baseURL: https://hq.keypup.io
  baseurl_source: declared
  description: 'Keypup API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Keypup API
  slug: keypup-io-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/keypup-io/plans/keypup-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keypup-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keypup-io/rules/keypup-io-rules.yml
  title: ''
  type: Spectral
  url: rules/keypup-io-rules.yml
- group: design
  href: https://artifacts.apis.io/keypup-io/json-ld/keypup-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keypup-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/keypup-io/vocabulary/keypup-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keypup-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keypup-io/data-model/keypup-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keypup-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.keypup.io/
- group: design
  href: https://artifacts.apis.io/keypup-io/conformance/keypup-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keypup-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keypup-io/llms/keypup-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keypup-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/keypup-io/well-known/keypup-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keypup-io-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/keypup-io/well-known/keypup-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keypup-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/keypup-io/hosts/keypup-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keypup-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/keypup-io/vendors/keypup-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keypup-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.keypup.io/security
- group: start
  title: ''
  type: Login
  url: https://hq.keypup.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.keypup.io/changelog
- group: auth
  href: https://artifacts.apis.io/keypup-io/security/keypup-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keypup-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keypup-io/security/keypup-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keypup-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keypup-io/security/keypup-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keypup-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keypup.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keypup.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://www.keypup.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.keypup.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keypup.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keypup.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.keypup.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.keypup.io/contact-us
coverage:
  checked: '2026-11-13'
  detail: Provider docs are rendered as a JavaScript SPA with no machine‑readable OpenAPI spec discovered.
  evidence:
  - status: 522
    url: https://api.keypup.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Keypup provides engineering intelligence platform that connects data from Git and project tools to business outcomes. It offers AI‑driven analytics, diagnostics, and monitoring to measure engineering impact, track metrics like DORA, issue cycle time, and AI usage. The platform includes a customizable dashboard, integrations with GitHub, Azure DevOps, GitLab, Bitbucket, and Jira, and an MCP server for building custom integrations. It aims to help businesses understand engineering performance and align work with strategic goals.
image: https://www.keypup.io/images/og/home-2026-10.jpg
json_schemas:
- name: PostGraphqlRequest
  property_count: 2
  slug: keypup-io-post-graphql-request
jsonld:
- class_count: 1
  name: Keypup Io Context
  property_count: 2
  slug: keypup-io-context
layout: provider
modified: '2026-11-13'
name: Keypup
nav: Providers
network: true
overview: 'Keypup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Artificial Intelligence, Analytics, DevOps, and Platform.


  The Keypup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keypup''s developer surface includes changelog, documentation, API reference, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Keypup Plans Pricing
  plan_count: 23
  slug: keypup-io-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Keypup API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: keypup-io-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 39.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 23.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keypup-io/keypup-io-2026-12-08T222656.png
security:
- kind: domain-security
  name: Keypup Domain Security
  slug: keypup-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keypup Vulnerability Disclosure
  slug: keypup-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Keypup Trust Center
  slug: keypup-io-trust-center
  summary_line: SOC 2, ISO 27001
slug: keypup-io
tags:
- Engineering
- Artificial Intelligence
- Analytics
- DevOps
- Platform
- Company
website: https://keypup.io/
---
