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
api_count: 1
apis:
- description: GraphQL API for Super Phone providing messaging and contact management operations.
  name: Super Phone GraphQL API
  slug: super-phone-graphql-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/super-phone/plans/super-phone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/super-phone-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/super-phone/llms/super-phone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-phone-llms.txt
- group: auth
  href: https://artifacts.apis.io/super-phone/well-known/super-phone-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/super-phone-support-security.txt
- group: agent
  href: https://artifacts.apis.io/super-phone/well-known/super-phone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/super-phone-well-known.yml
- group: other
  href: https://artifacts.apis.io/super-phone/hosts/super-phone-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/super-phone-hosts.yml
- group: other
  href: https://artifacts.apis.io/super-phone/vendors/super-phone-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/super-phone-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.superphone.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superphone.io/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superphone.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.superphone.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developers.superphone.io/
- group: auth
  href: https://artifacts.apis.io/super-phone/security/super-phone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-phone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superphone.io
created: '2026-12-22'
description: SuperPhone provides a comprehensive SMS marketing platform that enables businesses to engage customers through broadcast messaging, automated workflows, 1‑to‑1 communications, and voice capabilities. The service integrates with popular e‑commerce and marketing tools such as Shopify, Zapier, Kajabi, and ConvertKit, allowing seamless SMS sales and campaigns. SuperPhone also offers advanced analytics, case studies, and a blog that shares insights on messaging strategies. Users can access support resources, pricing details, and sign‑up for the platform via its web portal.
image: https://cdn.prod.website-files.com/613b6a61b65d2e53877eb864/61532be71b39c948d8dd6068_Website_OpenGraph_FINAL.png
layout: provider
modified: '2026-12-22'
name: Super Phone
nav: Providers
network: true
overview: 'Super Phone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, Communications, Voice, and Automation.


  Super Phone''s developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Super Phone Plans Pricing
  plan_count: 2
  slug: super-phone-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 20.4
      score: 10.8
      weight: 0.15
    base: 19.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Super Phone Domain Security
  slug: super-phone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: super-phone
tags:
- SMS
- Marketing
- Communications
- Voice
- Automation
- Company
website: https://www.superphone.io
---
