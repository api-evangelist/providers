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
- group: auth
  href: https://artifacts.apis.io/bilt-rewards/security/bilt-rewards-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bilt-rewards-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/9cbf992e-0c38-11ee-865f-029d78a187d9
- group: auth
  href: https://artifacts.apis.io/bilt-rewards/security/bilt-rewards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bilt-rewards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bilt.com/
- group: operate
  title: ''
  type: Support
  url: https://biltrewards.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.biltrewards.com/policies
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biltrewards.com/terms
- group: company
  title: ''
  type: Blog
  url: https://newsroom.biltrewards.com/
- group: other
  title: ''
  type: Licensing
  url: https://www.bilt.com/legal/licenses
- group: other
  href: https://artifacts.apis.io/bilt-rewards/privacy/bilt-rewards-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bilt-rewards-privacy-policy.yml
created: '2026-07-17'
description: Bilt Rewards (Bilt Technologies) is a fintech membership and loyalty program that lets renters and homeowners earn transferable points on rent and mortgage payments, with no fees, and redeem them for travel, everyday purchases, fitness, dining, or credit toward a future home down payment. Members also unlock benefits across 50,000+ neighborhood merchants and can use the co-branded Bilt Mastercard. Bilt operates regulated entities Bilt Payments LLC (money transmission) and Bilt Mortgages LLC (mortgage brokerage). The company is a consumer-facing app and card program; as of this enrichment pass it publishes no public developer API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bilt-rewards.png
layout: provider
modified: '2026-07-18'
name: Bilt Rewards
nav: Providers
network: true
overview: 'Bilt Rewards is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Rewards, Loyalty, and Payments.


  Bilt Rewards'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 19.5
      score: 10.7
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bilt-rewards/bilt-rewards-2026-07-25T203006.png
security:
- kind: domain-security
  name: Bilt Rewards Domain Security
  slug: bilt-rewards-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bilt Rewards Trust Center
  slug: bilt-rewards-trust-center
  summary_line: SOC 2, ISO 27001
slug: bilt-rewards
tags:
- Company
- Fintech
- Rewards
- Loyalty
- Payments
- Rent
- Mortgage
- Credit Cards
- Membership
website: https://www.bilt.com/
---
