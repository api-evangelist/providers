---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.sykes.com'', ''status'': 301, ''note'': ''declared website redirects to https://foundever.com/ — a different registrable domain (sykes.com -> foundever.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sykes Enterprises API provides access to platform services and data for enterprise integration and automation.
  name: Sykes Enterprises API
  slug: sykes-enterprises-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/sykes-enterprises/hosts/sykes-enterprises-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sykes-enterprises-hosts.yml
- group: other
  href: https://artifacts.apis.io/sykes-enterprises/vendors/sykes-enterprises-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sykes-enterprises-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sykes-enterprises/plans/sykes-enterprises-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sykes-enterprises-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sykes-enterprises/rate-limits/sykes-enterprises-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sykes-enterprises-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sykes-enterprises/finops/sykes-enterprises-finops.yml
  title: ''
  type: FinOps
  url: finops/sykes-enterprises-finops.yml
- group: auth
  href: https://artifacts.apis.io/sykes-enterprises/security/sykes-enterprises-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sykes-enterprises-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sykes
- group: company
  title: ''
  type: Website
  url: https://foundever.com
- group: company
  title: ''
  type: Blog
  url: https://foundever.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.foundever.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.foundever.com/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foundever.com/terms-of-use
coverage:
  checked: '2026-12-19'
  detail: Developer documentation at https://developer.sykes.com/docs was unreachable, providing no machine‑readable API specification.
  evidence:
  - status: null
    url: https://developer.sykes.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-04-19'
description: Sykes Enterprises, now operating under the Foundever brand, is a leading global provider of customer experience (CX) and business process outsourcing (BPO) services. The company delivers digital, voice, and AI‑driven solutions that help enterprises automate and enhance customer interactions across multiple channels. Its API platform offers programmatic access to account management, workforce optimization, analytics, and integration points for partners building custom workflows. The rebranding reflects a shift toward unified digital CX services while maintaining the legacy Sykes service portfolio.
finops:
- has_sources: true
  method: generated
  name: Sykes Enterprises Finops
  primary_unit: ''
  service_category: Customer Experience / BPO Services
  slug: sykes-enterprises-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sykes-enterprises.png
layout: provider
modified: '2026-04-19'
name: Sykes Enterprises
nav: Providers
network: true
overview: 'Sykes Enterprises is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include BPO, Customer Engagement, and Technology.


  Sykes Enterprises'' developer surface includes engineering blog, documentation, API reference, and 9 more developer resources.'
plans:
- name: Sykes Enterprises Plans Pricing
  plan_count: 1
  slug: sykes-enterprises-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Sykes Enterprises Rate Limits
  slug: sykes-enterprises-rate-limits
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sykes-enterprises/sykes-enterprises-2026-06-20T194815.png
security:
- kind: domain-security
  name: Sykes Enterprises Domain Security
  slug: sykes-enterprises-domain-security
  summary_line: DMARC
slug: sykes-enterprises
tags:
- BPO
- Customer Engagement
- Technology
website: https://foundever.com
---
