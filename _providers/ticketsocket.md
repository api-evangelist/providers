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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ticketsocket/hosts/ticketsocket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ticketsocket-hosts.yml
- group: other
  href: https://artifacts.apis.io/ticketsocket/vendors/ticketsocket-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ticketsocket-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ticketsocket/security/ticketsocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketsocket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ticketsocket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ticketsocket.com/
- group: operate
  title: ''
  type: Support
  url: https://support.ticketsocket.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://ticketsocket.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ticketsocket.com/premiere/pricing-rules/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ticketsocket.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ticketsocket.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/ticketsocket/terms/ticketsocket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ticketsocket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ticketsocket/privacy/ticketsocket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ticketsocket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ticketsocket/eligibility/ticketsocket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ticketsocket-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ticketsocket/ai-preferences/ticketsocket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ticketsocket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ticketsocket/data-license/ticketsocket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ticketsocket-data-license.yml
created: '2026-10-27'
description: TicketSocket provides a developer‑centric platform for event organizers to sell tickets and market events. Its RESTful APIs enable creating, managing, and tracking ticket sales, pricing rules, and marketing campaigns. The service emphasizes flexibility through a plug‑based architecture, allowing integration of analytics, email, social media, SEO, and advertising tools to maximize ticket revenue.
image: https://ticketsocket.com/wp-content/uploads/2024/10/spartan-races-ticketing-ticketsocket.png
layout: provider
modified: '2026-10-27'
name: TicketSocket
nav: Providers
network: true
overview: 'TicketSocket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Ticketing, and Marketing.


  TicketSocket''s developer surface includes documentation, support, engineering blog, pricing, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TicketSocket Domain Security
  slug: ticketsocket-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ticketsocket
tags:
- Company
- Event
- Ticketing
- Marketing
website: https://ticketsocket.com/
---
