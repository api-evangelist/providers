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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/donordock/well-known/donordock-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/donordock-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/donordock/plans/donordock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/donordock-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/donordock/llms/donordock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/donordock-llms.txt
- group: agent
  href: https://artifacts.apis.io/donordock/well-known/donordock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/donordock-well-known.yml
- group: other
  href: https://artifacts.apis.io/donordock/hosts/donordock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/donordock-hosts.yml
- group: other
  href: https://artifacts.apis.io/donordock/vendors/donordock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/donordock-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.donordock.com/terms-conditions-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.donordock.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.donordock.com/integrations/signupgenius
- group: commercial
  title: ''
  type: Pricing
  url: https://www.donordock.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.donordock.com/team/val-k
- group: auth
  href: https://artifacts.apis.io/donordock/security/donordock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donordock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://donordock.com/
- group: commercial
  href: https://artifacts.apis.io/donordock/terms/donordock-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/donordock-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/donordock/eligibility/donordock-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/donordock-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/donordock/ai-preferences/donordock-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/donordock-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/donordock/data-license/donordock-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/donordock-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://www.donordock.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: DonorDock provides a donor development platform for growing nonprofits, offering tools for donor management, online giving, fundraising, and project management. The SaaS solution integrates with thousands of apps and supports AI-driven fundraising, aiming to help nonprofit teams build relationships and increase donations.
image: https://cdn.prod.website-files.com/63ce9d04b1ff6e36cf514274/6532889f2379aa018d3524f7_a126195a26fa8bdb1cdca640b84f6ff1_Website%20Meta%20Description%20Image.webp
layout: provider
modified: '2026-10-27'
name: DonorDock
nav: Providers
network: true
overview: 'DonorDock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Software-as-a-Service, Fundraising, Donor Management, and Artificial Intelligence.


  DonorDock''s developer surface includes signup flow, pricing, and 15 more developer resources.'
plans:
- name: DonorDock Plans Pricing
  plan_count: 1
  slug: donordock-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/donordock/donordock-2026-11-03T130934.png
security:
- kind: domain-security
  name: DonorDock Domain Security
  slug: donordock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: donordock
tags:
- Non-Profit
- Software-as-a-Service
- Fundraising
- Donor Management
- Artificial Intelligence
website: https://donordock.com/
---
