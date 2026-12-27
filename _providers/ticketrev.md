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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ticketrev.com
- group: company
  title: ''
  type: About
  url: https://www.ticketrev.com/about-us
- group: start
  title: ''
  type: Login
  url: https://ticketrev.app/manage/login
- group: operate
  title: ''
  type: Support
  url: mailto:Support@ticketrev.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ticketrev.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ticketrev.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.ticketrev.com/security-and-compliance-commitments
- group: auth
  href: https://artifacts.apis.io/ticketrev/security/ticketrev-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ticketrev-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ticketrev/security/ticketrev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ticketrev-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ticketrev/compliance/ticketrev-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ticketrev-compliance.yml
created: '2026-07-17'
description: TicketRev (TICKR Holdings, Inc.) is a buyer-first ticketing platform for live sports and entertainment, founded in 2022. Its marketplace lets fans name their own price on tickets while giving teams and venues offer-based selling, flow purchasing, seat upgrades, and premium-inventory tools. Products span four solutions - Core (offer-based purchases), Breeze (flow purchasing), Upgrades (in-seat upgrades), and Premium (premium seating revenue) - and are used by MLB clubs including the Houston Astros, Miami Marlins, and Tampa Bay Rays. TicketRev is backed by Soma Capital, Groove Capital, 500 Global, and Techstars. The company publicly commits to SOC 2 Type II and PCI DSS security and compliance. No public developer API surface was found at the time of enrichment.
image: https://cdn.prod.website-files.com/64e8a789efa42eaf8fe4d068/64eca33042bb000fd2f19934_Webclip.png
layout: provider
modified: '2026-07-21'
name: TicketRev
nav: Providers
network: true
overview: 'TicketRev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Sports, Entertainment, and Marketplace.


  TicketRev''s developer surface includes support and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ticketrev/ticketrev-2026-09-02T163704.png
security:
- kind: domain-security
  name: TicketRev Domain Security
  slug: ticketrev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TicketRev Trust Center
  slug: ticketrev-trust-center
  summary_line: SOC 2 Type II, PCI DSS
slug: ticketrev
tags:
- Company
- Ticketing
- Sports
- Entertainment
- Marketplace
- Event
- Payments
website: https://www.ticketrev.com
---
