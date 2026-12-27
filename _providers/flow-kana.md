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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Flow Kana product data and operations.
  name: Flow Kana API
  slug: flow-kana-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flow-kana/llms/flow-kana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flow-kana-llms.txt
- group: agent
  href: https://artifacts.apis.io/flow-kana/well-known/flow-kana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flow-kana-well-known.yml
- group: other
  href: https://artifacts.apis.io/flow-kana/hosts/flow-kana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flow-kana-hosts.yml
- group: other
  href: https://artifacts.apis.io/flow-kana/vendors/flow-kana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flow-kana-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fkplus.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fkplus.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://fkplus.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/flow-kana/security/flow-kana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flow-kana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fkplus.com/
created: '2026-12-01'
description: Flow Kana is a cannabis wellness brand offering a range of cannabinoid‑infused products such as gummies, pre‑rolls, and adaptogen blends. Their mission is to combine plant medicine with scientific research to support menstrual comfort, sleep, energy, focus, and overall well‑being. The brand emphasizes natural ingredients, precise cannabinoid ratios, and holistic health benefits, providing products for daily use and specific health needs.
image: http://fkplus.com/cdn/shop/files/logo_black_7e56a1ef-0224-4b79-95fe-70a76261e67f.webp?v=1745501766
layout: provider
modified: '2026-12-01'
name: Flow Kana
nav: Providers
network: true
overview: Flow Kana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cannabis, Wellness, Supplements, Adaptogens, and Health.
random_paper: 16
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flow-kana/flow-kana-2026-12-08T210024.png
security:
- kind: domain-security
  name: Flow Kana Domain Security
  slug: flow-kana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flow-kana
tags:
- Cannabis
- Wellness
- Supplements
- Adaptogens
- Health
website: https://fkplus.com/
---
