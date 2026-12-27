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
api_count: 1
apis:
- description: Daisy Pay provides a platform connecting brands with creators to run influencer marketing campaigns.
  name: Daisy Pay API
  slug: daisy-pay-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/daisy-pay/hosts/daisy-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daisy-pay-hosts.yml
- group: other
  href: https://artifacts.apis.io/daisy-pay/vendors/daisy-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daisy-pay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/daisy-pay/security/daisy-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daisy-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daisypay.io/
- group: docs
  title: ''
  type: Documentation
  url: https://daisypay.io/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://daisypay.io/how
- group: company
  title: ''
  type: Blog
  url: https://daisypay.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daisypay.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daisypay.io/terms
coverage:
  checked: '2026-11-30'
  detail: Documentation pages return HTML shells and require JavaScript to render the API reference.
  evidence:
  - status: 200
    url: https://daisypay.io/resources
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Daisy Pay Inc. provides a platform that connects brands with content creators to amplify marketing campaigns through authentic social media engagement. The service enables brands to launch creator‑driven promotions, track performance, and boost organic reach, while creators can monetize their audiences via sponsored content. Daisy Pay offers tools for campaign management, analytics, and compliance, aiming to streamline influencer marketing for modern teams.
image: https://daisypay.io/n-assets/v3/img/opengraph.png
layout: provider
modified: '2026-11-30'
name: Daisy Pay
nav: Providers
network: true
overview: 'Daisy Pay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Influencer Marketing, Software-as-a-Service, and Creator Economy.


  Daisy Pay''s developer surface includes documentation, getting-started guide, engineering blog, and 6 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Daisy Pay Domain Security
  slug: daisy-pay-domain-security
  summary_line: TLSv1.3 · DMARC
slug: daisy-pay
tags:
- Company
- Payments
- Influencer Marketing
- Software-as-a-Service
- Creator Economy
website: https://daisypay.io/
---
