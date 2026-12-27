---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    operation_distinctiveness: na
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
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer reference guides and benchmarks for RankCert APIs
  name: RankCert API
  slug: rankcert-api
- description: 'RankCert API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: RankCert API
  slug: rankcert-com-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/rankcert-com/plans/rankcert-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankcert-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankcert-com/rules/rankcert-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rankcert-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rankcert-com/vocabulary/rankcert-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rankcert-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rankcert-com/conformance/rankcert-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankcert-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankcert-com/llms/rankcert-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rankcert-com-llms.txt
- group: other
  href: https://artifacts.apis.io/rankcert-com/hosts/rankcert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankcert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankcert-com/vendors/rankcert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankcert-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://rankcert.com/support
- group: auth
  title: ''
  type: Security
  url: https://rankcert.com/tag/security
- group: start
  title: ''
  type: Login
  url: https://rankcert.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rankcert.com/blog/hub/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://rankcert.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://rankcert.com/blog
- group: auth
  href: https://artifacts.apis.io/rankcert-com/security/rankcert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankcert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rankcert.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rankcert.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rankcert.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://rankcert.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://rankcert.com/pricing
created: '2026-11-22'
description: RankCert provides a free Product Hunt alternative and launch board platform that aggregates product launches, rankings, and analytics. It offers tools for creators to showcase products, track weekly rankings, and engage with a community of makers and users. The service includes features such as product listings, analytics dashboards, and a marketplace for tools, aiming to help startups gain visibility and feedback.
image: https://cdn.rankcert.com/og/rankcert/site/home.png?v=2
layout: provider
modified: '2026-11-22'
name: RankCert
nav: Providers
network: true
overview: 'RankCert is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Product Launch, Analytics, and Community.


  The RankCert catalog on APIs.io includes 1 Spectral governance ruleset.


  RankCert''s developer surface includes support, changelog, engineering blog, API reference, pricing, and 14 more developer resources.'
plans:
- name: RankCert Plans Pricing
  plan_count: 5
  slug: rankcert-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: RankCert API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: rankcert-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 31.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RankCert Domain Security
  slug: rankcert-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankcert-com
tags:
- Company
- Software-as-a-Service
- Product Launch
- Analytics
- Community
website: https://rankcert.com/
---
