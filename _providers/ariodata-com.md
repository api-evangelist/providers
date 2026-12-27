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
- group: agent
  href: https://artifacts.apis.io/ariodata-com/llms/ariodata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ariodata-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ariodata-com/hosts/ariodata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariodata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariodata-com/vendors/ariodata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariodata-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ariodata-com/security/ariodata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariodata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ariodata.com/
- group: company
  title: ''
  type: Blog
  url: https://ariodata.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://ariodata.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ariodata.com/corelens-privacy
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.ariodata.com/
created: '2026-12-09'
description: Ario (ariodata.com) provides verified behavioral intelligence built on consent-based, SKU-level, cross-retailer purchase data. Its products are Ario Link, a consent-based purchase data connector that lets brands recruit their customers and receive their purchase data, and Ario CoreLens, an analytics hub and on-demand audience research tool grounded in real purchases, plus an agentic simulation sandbox built on consumer digital twins. It serves customer insights teams, survey and insights platforms, marketing teams and retail media networks. Backed by Wing Venture Capital.
image: https://ariodata.com/og-image.png?v=3
layout: provider
modified: '2026-12-09'
name: Ario
nav: Providers
network: true
overview: 'Ario is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Data, Purchase Data, Market Research, and Consumer Insights.


  Ario''s developer surface includes engineering blog, support, sandbox, and 6 more developer resources.'
plans:
- name: Ario Plans Pricing
  plan_count: 0
  slug: ariodata-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Ario Rate Limits
  slug: ariodata-com-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ario Domain Security
  slug: ariodata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ariodata-com
tags:
- Company
- Consumer Data
- Purchase Data
- Market Research
- Consumer Insights
- Retail Media
- Digital Twin
- Privacy
website: https://ariodata.com/
---
