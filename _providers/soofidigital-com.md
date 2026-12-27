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
- group: commercial
  href: https://artifacts.apis.io/soofidigital-com/plans/soofidigital-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soofidigital-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/soofidigital-com/llms/soofidigital-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soofidigital-com-llms.txt
- group: other
  href: https://artifacts.apis.io/soofidigital-com/hosts/soofidigital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soofidigital-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soofidigital-com/vendors/soofidigital-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soofidigital-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soofidigital.com/terms-of-service/
- group: auth
  href: https://artifacts.apis.io/soofidigital-com/security/soofidigital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soofidigital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soofidigital.com/
- group: docs
  title: ''
  type: Documentation
  url: https://soofidigital.com/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://soofidigital.com/pricing/
- group: operate
  title: ''
  type: Contact
  url: https://soofidigital.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soofidigital.com/privacy-policy/
coverage:
  checked: '2026-11-25'
  detail: Soofi Digital provides digital agency services and does not expose a software API.
  evidence:
  - status: 200
    url: https://soofidigital.com/
  reason: not-a-software-company
  state: none
created: '2026-11-25'
description: Soofi Digital, trading as Learn With Soofi LLC, is a US‑registered digital agency offering web design, SEO, and marketing services. It serves US clients with teams in Lahore, Saudi Arabia, and the United States, providing website builds, redesigns, migrations, care plans, and custom integrations. The company emphasizes 24/7 support via an AI assistant and guarantees daily overlap with US business hours.
image: https://soofidigital.com/wp-content/uploads/brand/social-card.jpg
layout: provider
modified: '2026-11-25'
name: Soofi Digital
nav: Providers
network: true
overview: 'Soofi Digital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Agency, Web Design, SEO, Marketing, and US Business.


  Soofi Digital''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Soofi Digital Plans Pricing
  plan_count: 3
  slug: soofidigital-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Soofi Digital Domain Security
  slug: soofidigital-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soofidigital-com
tags:
- Digital Agency
- Web Design
- SEO
- Marketing
- US Business
website: https://soofidigital.com/
---
