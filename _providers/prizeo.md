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
- group: auth
  href: https://artifacts.apis.io/prizeo/security/prizeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prizeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prizeo.com
- group: company
  title: ''
  type: About
  url: https://www.prizeo.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.prizeo.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.prizeo.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prizeo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prizeo.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/prizeo/privacy/prizeo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prizeo-privacy-policy.yml
created: '2026-07-17'
description: 'Prizeo is a charity fundraising platform that runs celebrity-driven online sweepstakes: supporters donate as little as $10 to a participating cause to be entered for a chance to win once-in-a-lifetime experiences and prizes with well-known names in music, sports, and entertainment. Campaigns run on behalf of charities and celebrity partners, donations are processed online (Stripe and PayPal), and winners are selected by raffle under published official rules. Prizeo operates as part of the Charity Network family of fundraising brands (alongside Charitybuzz) and was backed by Battery Ventures. It is a consumer-facing web application; the /api/v1 and /api/v2 endpoints observed on the site are private backends for its own React frontend rather than a documented, public developer API — there is no developer portal, OpenAPI, SDKs, or public API program.'
image: https://www.prizeo.com/assets/images/favicon/apple-touch-icon-152x152.f9462e.png
layout: provider
modified: '2026-07-20'
name: Prizeo
nav: Providers
network: true
overview: 'Prizeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Charity, Fundraising, Sweepstakes, and Non-Profit.


  Prizeo''s developer surface includes FAQ, support, and 6 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prizeo/prizeo-2026-09-02T152053.png
security:
- kind: domain-security
  name: Prizeo Domain Security
  slug: prizeo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prizeo
tags:
- Company
- Charity
- Fundraising
- Sweepstakes
- Non-Profit
- Donations
- Payments
- Entertainment
website: https://www.prizeo.com
---
