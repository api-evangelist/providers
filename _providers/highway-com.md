---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.highway.com/v2
  baseurl_source: declared
  description: 'Highway API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Highway API
  slug: highway-com-api
artifact_total: 3
common:
- group: operate
  title: ''
  type: Support
  url: https://help.highway.com/en/
- group: design
  href: https://artifacts.apis.io/highway-com/rules/highway-com-rules.yml
  title: ''
  type: Spectral
  url: rules/highway-com-rules.yml
- group: design
  href: https://artifacts.apis.io/highway-com/vocabulary/highway-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/highway-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/highway-com/conformance/highway-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/highway-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/highway-com/llms/highway-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/highway-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/highway-com/well-known/highway-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/highway-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/highway-com/well-known/highway-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/highway-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/highway-com/hosts/highway-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/highway-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/highway-com/vendors/highway-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/highway-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.highway.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://highway.com/plans
- group: company
  title: ''
  type: Newsroom
  url: https://highway.com/news
- group: start
  title: ''
  type: Login
  url: https://highway.com/broker/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.highway.com/
- group: auth
  href: https://artifacts.apis.io/highway-com/security/highway-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/highway-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://highway.com/
- group: company
  title: ''
  type: Blog
  url: https://highway.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://highway.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://highway.com/privacy-policy
coverage:
  checked: '2026-11-15'
  detail: Documentation at https://docs.highway.com is a JavaScript-rendered portal with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://docs.highway.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Highway provides Carrier Identity® solutions for freight brokers and carriers, offering tools such as Load Lock, Trusted Freight Exchange, and Lane Intelligence. Their platform helps verify carrier credentials, prevent fraud, and improve compliance across the transportation industry. Founded to bring trusted identity to logistics, Highway serves a broad range of customers with a suite of products that enhance safety, efficiency, and transparency in freight operations.
image: https://cdn.prod.website-files.com/62d561c63ac5303b9f85d252/6acf605f02d76efd658bd501_Home_Open%20Graph.webp
layout: provider
modified: '2026-11-15'
name: Highway
nav: Providers
network: true
overview: 'Highway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Carrier Identity, Freight Brokers, 3PL, and Trusted Freight Exchange.


  The Highway catalog on APIs.io includes 1 Spectral governance ruleset.


  Highway''s developer surface includes support, pricing, documentation, engineering blog, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Highway API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: highway-com-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    base: 26.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 11.6
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/highway-com/highway-com-2026-12-08T214639.png
security:
- kind: domain-security
  name: Highway Domain Security
  slug: highway-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: highway-com
tags:
- Carrier Identity
- Freight Brokers
- 3PL
- Trusted Freight Exchange
website: https://highway.com/
---
