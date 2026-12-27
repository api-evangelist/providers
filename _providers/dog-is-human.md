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
  href: https://artifacts.apis.io/dog-is-human/llms/dog-is-human-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dog-is-human-llms.txt
- group: agent
  href: https://artifacts.apis.io/dog-is-human/well-known/dog-is-human-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dog-is-human-well-known.yml
- group: other
  href: https://artifacts.apis.io/dog-is-human/hosts/dog-is-human-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dog-is-human-hosts.yml
- group: other
  href: https://artifacts.apis.io/dog-is-human/vendors/dog-is-human-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dog-is-human-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dogishuman.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.dogishuman.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://dogishuman.com/account/login
- group: docs
  title: ''
  type: Documentation
  url: https://dogishuman.com/blogs/guides
- group: company
  title: ''
  type: Blog
  url: https://dogishuman.com/pages/blog
- group: auth
  href: https://artifacts.apis.io/dog-is-human/security/dog-is-human-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dog-is-human-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dogishuman.com/
created: '2026-11-30'
description: Dog is Human is a pet health company offering human‑grade supplements for dogs. Their mission is to raise the standard of canine wellness by providing science‑backed, veterinarian‑formulated products. The company emphasizes clinical research partnerships with universities and a commitment to transparency, quality, and pet owner education. They serve a community of over 200,000 dog parents, offering multivitamins, joint support, and fish oil supplements, all crafted with premium ingredients and rigorous testing.
image: http://dogishuman.com/cdn/shop/files/DiH_1200_x_628_px_copy_9fe20c83-9120-45b8-bf83-404c77051598.png?v=1648699260
layout: provider
modified: '2026-11-30'
name: Dog is Human
nav: Providers
network: true
overview: 'Dog is Human is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pet Health, Supplements, Veterinary, Dog Wellness, and Human-Grade.


  Dog is Human''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dog is Human Domain Security
  slug: dog-is-human-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dog-is-human
tags:
- Pet Health
- Supplements
- Veterinary
- Dog Wellness
- Human-Grade
website: https://dogishuman.com/
---
