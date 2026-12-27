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
- group: company
  title: ''
  type: Website
  url: https://www.nebex.com
- group: start
  title: ''
  type: SignUp
  url: https://invite.nebex.com
- group: operate
  title: ''
  type: Support
  url: https://www.nebex.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nebex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nebex.com/privacy
- group: auth
  href: https://artifacts.apis.io/nebex/security/nebex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nebex-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nebex/terms/nebex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nebex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nebex/privacy/nebex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nebex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nebex/eligibility/nebex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nebex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nebex/data-license/nebex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nebex-data-license.yml
created: '2026-07-17'
description: Nebex operates Nebra Exchange, an exchange platform for the global space economy that connects commercial space suppliers, sovereign buyers such as governments and space agencies, and financial institutions. The platform aims to standardize space-commerce infrastructure so demand can find supply faster, workflows can be coordinated across multilateral participants, and capital can participate through transparent structures, facilitating complex transactions from demand to delivery including sourcing, coordination, and settlement. Founded by Tejpaul Bhatia (CEO) and Anand Subramanian (COO), both formerly of Axiom Space, Nebex is backed by GV. The company currently offers early, invite-based access to the Nebra Exchange platform and does not yet publish a public API, developer portal, or SDK program.
image: https://cdn.prod.website-files.com/69d7ce76ca1b5fcddfbd6f08/69e4ee154fb05506898127bf_safeimagekit-resized-logoW%20(1).png
layout: provider
modified: '2026-07-20'
name: Nebex
nav: Providers
network: true
overview: 'Nebex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Space Economy, Space Commerce, and Marketplace.


  Nebex''s developer surface includes signup flow, support, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nebex/nebex-2026-08-07T184759.png
security:
- kind: domain-security
  name: Nebex Domain Security
  slug: nebex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nebex
tags:
- Company
- Frontier Tech
- Space Economy
- Space Commerce
- Marketplace
- Exchange
- Settlement
- GV Portfolio
website: https://www.nebex.com
---
