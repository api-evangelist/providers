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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ticketsauce/vendors/ticketsauce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ticketsauce-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ticketsauce/llms/ticketsauce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ticketsauce-llms.txt
- group: other
  href: https://artifacts.apis.io/ticketsauce/hosts/ticketsauce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ticketsauce-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ticketsauce.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ticketsauce.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ticketsauce.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ticketsauce.com/
- group: auth
  href: https://artifacts.apis.io/ticketsauce/security/ticketsauce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketsauce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ticketsauce.com/
coverage:
  checked: '2026-12-23'
  detail: No public API documentation or machine‑readable spec was found on the website.
  evidence:
  - status: 200
    url: https://www.ticketsauce.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TicketSauce provides a white‑label ticketing and marketing software platform that enables event organizers, venues, and attractions to sell tickets online under their own brand. The platform supports a range of live events, including concerts, festivals, sports tournaments, food and beverage events, and timed‑entry attractions, and integrates with CRM and marketing tools such as Mailchimp, Drip, and Zapier.
image: https://lirp.cdn-website.com/f8f79f58/dms3rep/multi/opt/Ticketsauce+Homepage+Social+Share+Graphic-1920w.png
layout: provider
modified: '2026-12-23'
name: TicketSauce
nav: Providers
network: true
overview: 'TicketSauce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, White Label, Event Management, Marketing, and Venues.


  TicketSauce''s developer surface includes pricing, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TicketSauce Domain Security
  slug: ticketsauce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ticketsauce
tags:
- Ticketing
- White Label
- Event Management
- Marketing
- Venues
- Festivals
- Attractions
website: https://www.ticketsauce.com/
---
