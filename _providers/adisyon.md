---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
asyncapis:
- description: ''
  name: Adisyon Webhooks
  slug: adisyon-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/adisyon/rate-limits/adisyon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adisyon-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/adisyon/asyncapi/adisyon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adisyon-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/adisyon/llms/adisyon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adisyon-llms.txt
- group: other
  href: https://artifacts.apis.io/adisyon/hosts/adisyon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adisyon-hosts.yml
- group: other
  href: https://artifacts.apis.io/adisyon/vendors/adisyon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adisyon-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://adisyo.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.adisyo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adisyo
- group: auth
  href: https://artifacts.apis.io/adisyon/security/adisyon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adisyon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adisyo.com
coverage:
  checked: '2026-11-29'
  detail: The developer portal pages are rendered client‑side JavaScript with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.adisyo.com/adisyo-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Adisyon provides a cloud‑based restaurant and café point‑of‑sale (POS) system that enables businesses to manage orders, payments, inventory, and courier tracking from a unified platform. The solution supports multi‑branch operations, digital menus, self‑service kiosks, and integrates with e‑commerce partners such as Trendyol and Yemeksepeti. Customers cite improved reporting, real‑time stock alerts, and seamless integration with hotel management software as key benefits.
image: https://framerusercontent.com/images/RVOZvnF5kqlwyjQH90xdaMwbU.png
layout: provider
modified: '2026-11-29'
name: Adisyon
nav: Providers
network: true
overview: 'Adisyon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Restaurant, Software-as-a-Service, and Turkish.


  The Adisyon catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Adisyon''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 7
  name: Adisyon Rate Limits
  slug: adisyon-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adisyon/adisyon-2026-12-08T091138.png
security:
- kind: domain-security
  name: Adisyon Domain Security
  slug: adisyon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adisyon
tags:
- Company
- Point-of-Sale
- Restaurant
- Software-as-a-Service
- Turkish
website: https://adisyo.com
---
