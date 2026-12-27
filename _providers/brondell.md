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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/brondell/llms/brondell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brondell-llms.txt
- group: other
  href: https://artifacts.apis.io/brondell/hosts/brondell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brondell-hosts.yml
- group: other
  href: https://artifacts.apis.io/brondell/vendors/brondell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brondell-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brondell.com/about-us/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/brondell/security/brondell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brondell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brondell.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.brondell.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.brondell.com/healthy-living-blog
- group: operate
  title: ''
  type: Support
  url: https://help.brondell.com/hc/en-us
- group: other
  href: https://artifacts.apis.io/brondell/privacy/brondell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brondell-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: Main site returns a JavaScript shell; no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.brondell.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Brondell designs and manufactures innovative bathroom and home wellness products, including bidets, water filtration systems, air purifiers, and shower accessories. The company focuses on health‑focused solutions that improve hygiene, water quality, and indoor air, offering both consumer and commercial lines. Brondell’s products are sold online and through retailers, and the brand maintains a robust support and resource hub for customers.
layout: provider
modified: '2026-10-06'
name: Brondell
nav: Providers
network: true
overview: 'Brondell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bathroom, Wellness, Homes, and Filtration.


  Brondell''s developer surface includes documentation, engineering blog, support, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brondell/brondell-2026-11-03T122706.png
security:
- kind: domain-security
  name: Brondell Domain Security
  slug: brondell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brondell
tags:
- Company
- Bathroom
- Wellness
- Homes
- Filtration
website: https://www.brondell.com
---
