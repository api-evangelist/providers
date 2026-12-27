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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/good-clean-love/llms/good-clean-love-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/good-clean-love-llms.txt
- group: agent
  href: https://artifacts.apis.io/good-clean-love/well-known/good-clean-love-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/good-clean-love-well-known.yml
- group: other
  href: https://artifacts.apis.io/good-clean-love/hosts/good-clean-love-hosts.yml
  title: ''
  type: Hosts
  url: hosts/good-clean-love-hosts.yml
- group: other
  href: https://artifacts.apis.io/good-clean-love/vendors/good-clean-love-vendors.yml
  title: ''
  type: Vendors
  url: vendors/good-clean-love-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodcleanlove.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodcleanlove.com/pages/privacy-policy
- group: auth
  href: https://artifacts.apis.io/good-clean-love/security/good-clean-love-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/good-clean-love-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodcleanlove.com/
coverage:
  checked: '2026-12-02'
  detail: The provider’s site is a Shopify storefront rendered with JavaScript, offering no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://goodcleanlove.com/api/graphql
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Good Clean Love is a feminine hygiene and organic personal lubricant brand dedicated to providing safe, sustainable, and inclusive intimate care products. Founded with a mission to empower individuals through transparent ingredient sourcing and cruelty‑free formulations, the company offers a range of lubricants, washes, wipes, and fertility‑support items. Their products are designed for comfort, health, and pleasure, and the brand emphasizes education, community engagement, and environmental responsibility across its operations.
image: http://goodcleanlove.com/cdn/shop/files/Good_Clean_Love_NEW_2024_logo_Email_f80b283b-b6f8-42a5-a24e-8d11c8fdf600.png?v=1768421191
layout: provider
modified: '2026-12-02'
name: Good Clean Love
nav: Providers
network: true
overview: Good Clean Love is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feminine Hygiene, Organic, Personal Lubricant, and Sustainable.
random_paper: 28
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/good-clean-love/good-clean-love-2026-12-08T212845.png
security:
- kind: domain-security
  name: Good Clean Love Domain Security
  slug: good-clean-love-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: good-clean-love
tags:
- Company
- Feminine Hygiene
- Organic
- Personal Lubricant
- Sustainable
website: https://goodcleanlove.com/
---
