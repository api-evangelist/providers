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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/freshoa644/plans/freshoa644-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshoa644-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freshoa644/llms/freshoa644-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshoa644-llms.txt
- group: agent
  href: https://artifacts.apis.io/freshoa644/well-known/freshoa644-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freshoa644-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fresho.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.fresho.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fresho.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fresho.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.fresho.com/login
- group: other
  href: https://artifacts.apis.io/freshoa644/hosts/freshoa644-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freshoa644-hosts.yml
- group: other
  href: https://artifacts.apis.io/freshoa644/vendors/freshoa644-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/freshoa644-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freshoa644/security/freshoa644-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshoa644-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fresho.com
coverage:
  checked: '2026-12-19'
  detail: The provider's website offers no public developer documentation or API reference, and all attempts to locate OpenAPI/Swagger files returned 404.
  evidence:
  - status: 404
    url: https://www.fresho.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Freshoa644 provides an Order & Operations Management System tailored for fresh food wholesalers, enabling them to streamline order processing, inventory management, and customer interactions. The platform offers features such as real‑time order tracking, automated invoicing, supplier coordination, and analytics to improve efficiency and reduce waste in the fresh food supply chain.
image: https://d1muyruz985mxu.cloudfront.net/images/_1200x630_crop_center-center_82_none/fresh-food-supplier-packing-lettuce.jpg?mtime=1756371512
layout: provider
modified: '2026-12-02'
name: Freshoa644
nav: Providers
network: true
overview: 'Freshoa644 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Order Management, Fresh Food, Wholesalers, and Software-as-a-Service.


  Freshoa644''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: Freshoa644 Plans Pricing
  plan_count: 3
  slug: freshoa644-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 19.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 19.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshoa644/freshoa644-2026-12-08T210838.png
security:
- kind: domain-security
  name: Freshoa644 Domain Security
  slug: freshoa644-domain-security
  summary_line: TLSv1.3 · DMARC
slug: freshoa644
tags:
- Company
- Order Management
- Fresh Food
- Wholesalers
- Software-as-a-Service
website: https://www.fresho.com
---
