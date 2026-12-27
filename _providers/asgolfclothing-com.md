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
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/asgolfclothing-com/llms/asgolfclothing-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asgolfclothing-com-llms.txt
- group: other
  href: https://artifacts.apis.io/asgolfclothing-com/hosts/asgolfclothing-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asgolfclothing-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/asgolfclothing-com/vendors/asgolfclothing-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asgolfclothing-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asgolfclothing-com/security/asgolfclothing-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asgolfclothing-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asgolfclothing.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asgolfclothing.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://asgolfclothing.com/contact
- group: other
  href: https://artifacts.apis.io/asgolfclothing-com/privacy/asgolfclothing-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asgolfclothing-com-privacy-policy.yml
coverage:
  checked: '2026-11-01'
  detail: Black Label Golf is a retail apparel brand with no public API surface.
  evidence:
  - status: 200
    url: https://asgolfclothing.com/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: Black Label Golf is a premium golf apparel brand offering classic polo collections, jackets, and accessories. The site features a resource library with practical notes on fit, fabric, layering, and garment care, as well as an about page detailing the company story and commitment to quality. Customers can explore the collection, learn about product care, and contact the brand through the website.
image: https://asgolfclothing.com/assets/img/black-label/golf/optimized-20261020/BLG-001.webp
layout: provider
modified: '2026-11-01'
name: Black Label Golf
nav: Providers
network: true
overview: 'Black Label Golf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Golf, Apparel, Fashion, E-Commerce, and Sports.


  Black Label Golf''s developer surface includes support and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.66
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asgolfclothing-com/asgolfclothing-com-2026-12-08T192922.png
security:
- kind: domain-security
  name: Black Label Golf Domain Security
  slug: asgolfclothing-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: asgolfclothing-com
tags:
- Golf
- Apparel
- Fashion
- E-Commerce
- Sports
website: https://asgolfclothing.com/
---
