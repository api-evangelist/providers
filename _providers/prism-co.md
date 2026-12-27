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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/prism-co/hosts/prism-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prism-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/prism-co/vendors/prism-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prism-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prism-co/security/prism-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prism-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prism.co/
coverage:
  checked: '2026-12-23'
  detail: Prism's only web presence is one static marketing page at prism.co (S3/CloudFront; every other path, including robots.txt, sitemap.xml and /.well-known/security.txt, returns S3 AccessDenied 403), with no docs, developer portal or sign-up link, and api.prism.co and docs.prism.co do not resolve.
  evidence:
  - status: 200
    url: https://prism.co/
  - status: 403
    url: https://prism.co/robots.txt
  - status: 404
    url: https://app.prism.co/
  - status: 403
    url: https://prism.co/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Prism (Prysm Financial Technology Inc.) is a marketplace that provides liquidity to startup founders, employees and investors through non-recourse loans secured by private company shares, connecting borrowers with lenders so shareholders can access cash without selling equity. Prism publishes no public API, developer portal or documentation; its web presence is a single static marketing page at prism.co. Backed by Pantera Capital.
layout: provider
modified: '2026-12-23'
name: Prism
nav: Providers
network: true
overview: Prism is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Fintech, and Startup Equity.
plans:
- name: Prism Plans Pricing
  plan_count: 0
  slug: prism-co-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Prism Rate Limits
  slug: prism-co-rate-limits
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prism Domain Security
  slug: prism-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prism-co
tags:
- Company
- Financial Services
- Lending
- Fintech
- Startup Equity
- Liquidity
- Marketplace
website: https://prism.co/
---
