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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/allover-art/llms/allover-art-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allover-art-llms.txt
- group: other
  href: https://artifacts.apis.io/allover-art/a2a/allover-art-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allover-art-a2a.yml
- group: agent
  href: https://artifacts.apis.io/allover-art/well-known/allover-art-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allover-art-well-known.yml
- group: other
  href: https://artifacts.apis.io/allover-art/hosts/allover-art-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allover-art-hosts.yml
- group: other
  href: https://artifacts.apis.io/allover-art/vendors/allover-art-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allover-art-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allover.art/info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allover.art/info/privacy
- group: company
  title: ''
  type: Blog
  url: https://allover.art/blog
- group: auth
  href: https://artifacts.apis.io/allover-art/security/allover-art-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allover-art-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allover.art/
- group: commercial
  href: https://artifacts.apis.io/allover-art/terms/allover-art-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allover-art-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allover-art/privacy/allover-art-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allover-art-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allover-art/eligibility/allover-art-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allover-art-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/allover-art/ai-preferences/allover-art-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/allover-art-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/allover-art/data-license/allover-art-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/allover-art-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No public developer program or API documentation is available on the site.
  evidence:
  - status: 200
    url: https://allover.art/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: All-Over Print Tees is an online retailer offering over 2,800 custom designs printed on 100% cotton apparel. Customers can choose from a wide range of themes including skulls, cats, galaxy, florals, and more, with vibrant, durable dye that won't crack or peel. The platform provides a seamless shopping experience, detailed product information, and worldwide shipping, catering to both individual consumers and bulk orders for events or merchandise.
layout: provider
modified: '2026-11-01'
name: All-Over Print Tees
nav: Providers
network: true
overview: 'All-Over Print Tees is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Print on Demand, Graphic Tees, and Worldwide Shipping.


  All-Over Print Tees'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allover-art/allover-art-2026-12-08T192000.png
security:
- kind: domain-security
  name: All-Over Print Tees Domain Security
  slug: allover-art-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allover-art
tags:
- Print on Demand
- Graphic Tees
- Worldwide Shipping
website: https://allover.art/
---
