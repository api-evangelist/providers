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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/ghst-io/well-known/ghst-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ghst-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/ghst-io/well-known/ghst-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ghst-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ghst-io/hosts/ghst-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ghst-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ghst-io/security/ghst-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghst-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ghst.io/
- group: start
  title: ''
  type: Login
  url: https://app.ghst.io/
- group: operate
  title: ''
  type: Contact
  url: https://www.ghst.io/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.ghst.io/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ghst.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ghst.io/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ghst_io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ghosts-inc/
created: '2026-12-16'
description: Ghost (Ghosts Inc., ghst.io) is an AI-native, data-driven B2B distribution platform that connects established consumer brands with retailers and resellers to move wholesale and surplus inventory. Sellers list inventory with controls over pricing, distribution channels, retailers and geographies, selling with discretion on a members-only marketplace, while buyers from large retailers to marketplace sellers get access to branded products and inventory intelligence. Backed by Union Square Ventures. No public API, developer portal or API documentation was found on its site.
image: https://framerusercontent.com/assets/5VjCloio0dzA1YICC5ANXaQTJUY.png
layout: provider
modified: '2026-12-16'
name: Ghost
nav: Providers
network: true
overview: Ghost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, Wholesale, Inventory, and Marketplace.
plans:
- name: Ghost Plans Pricing
  plan_count: 0
  slug: ghst-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Ghost Rate Limits
  slug: ghst-io-rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.4
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ghost Domain Security
  slug: ghst-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ghst-io
tags:
- Company
- Commerce
- Wholesale
- Inventory
- Marketplace
- Retail
- B2B
- Supply Chain
website: https://www.ghst.io/
---
