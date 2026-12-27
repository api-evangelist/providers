---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://cheerfulgiving.com'', ''status'': 302, ''note'': ''declared website redirects to https://goodworldnow.com/ — a different registrable domain (cheerfulgiving.com -> goodworldnow.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bstow/security/bstow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bstow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bstow/well-known/bstow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bstow-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://cheerfulgiving.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.goodworldnow.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://launch.goodworldnow.com/en/
- group: operate
  title: ''
  type: Support
  url: https://goodworldnow.com/contact
- group: company
  title: ''
  type: Blog
  url: https://goodworldnow.com/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://goodworldnow.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cheerfulgiving.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodworldnow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodworldnow.com/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://goodworldnow.com/integrations
- group: other
  href: https://artifacts.apis.io/bstow/privacy/bstow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bstow-privacy-policy.yml
created: '2026-07-17'
description: Bstow is a fintech-for-good startup whose flagship product, Cheerful Giving, lets nonprofits and their supporters raise money through spare-change round-up donations, recurring gifts, and branded campaign pages. Backed by 500 Global, Bstow's Cheerful Giving product now operates as part of the Goodworld social-impact platform (goodworldnow.com), which layers on giving forms, events, peer-to-peer and workplace/payroll giving, text engagement, and an impact CRM. The platform documents webhooks and partner integrations (Salesforce, Stripe, PayPal, Klaviyo, Zapier, Fundraise Up) but does not publish a public, self-serve API reference or OpenAPI specification; API access is arranged directly with the vendor through a sales-gated developer portal. This profile was surfaced from the 500 Global portfolio and enriched by the pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bstow.png
layout: provider
modified: '2026-07-18'
name: Bstow
nav: Providers
network: true
overview: 'Bstow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Non-Profit, Fundraising, Donations, and Charitable Giving.


  Bstow''s developer surface includes support, engineering blog, pricing, signup flow, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 17.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 15.3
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
screenshot: https://apis.io/screenshots/bstow/bstow-2026-07-25T204018.png
security:
- kind: domain-security
  name: Bstow Domain Security
  slug: bstow-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bstow
tags:
- Company
- Non-Profit
- Fundraising
- Donations
- Charitable Giving
- Social Impact
- Fintech
- Payments
- Round-Up Donations
website: https://cheerfulgiving.com
---
