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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides simulation and calculation endpoints for Bitcoin DCA strategies as described in the Knowledge base.
  name: BTC DCA Engine API
  slug: btc-dca-engine-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/btcdcaengine-com/llms/btcdcaengine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/btcdcaengine-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/btcdcaengine-com/well-known/btcdcaengine-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/btcdcaengine-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/btcdcaengine-com/hosts/btcdcaengine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/btcdcaengine-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/btcdcaengine-com/vendors/btcdcaengine-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/btcdcaengine-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://btcdcaengine.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://btcdcaengine.com/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://btcdcaengine.com/docs
- group: company
  title: ''
  type: Blog
  url: https://btcdcaengine.com/blog
- group: auth
  href: https://artifacts.apis.io/btcdcaengine-com/security/btcdcaengine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/btcdcaengine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://btcdcaengine.com/
- group: commercial
  href: https://artifacts.apis.io/btcdcaengine-com/terms/btcdcaengine-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/btcdcaengine-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/btcdcaengine-com/privacy/btcdcaengine-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/btcdcaengine-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/btcdcaengine-com/eligibility/btcdcaengine-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/btcdcaengine-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/btcdcaengine-com/ai-preferences/btcdcaengine-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/btcdcaengine-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/btcdcaengine-com/data-license/btcdcaengine-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/btcdcaengine-com-data-license.yml
created: '2026-11-03'
description: BTC DCA Engine provides a web-based tool to simulate dollar-cost averaging (DCA) strategies for Bitcoin and other assets. Users can model historical price accumulation, compare Bitcoin against Ethereum, gold, stocks, and real estate, and visualize portfolio growth over time. The service is free to try and offers detailed charts and data export options.
image: https://btcdcaengine.com/social-preview-sentence-v2.jpg
layout: provider
modified: '2026-11-03'
name: BTC DCA Engine
nav: Providers
network: true
overview: 'BTC DCA Engine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, DCA, Calculator, Finance, and Cryptocurrency.


  BTC DCA Engine''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BTC DCA Engine Domain Security
  slug: btcdcaengine-com-domain-security
  summary_line: TLSv1.3
slug: btcdcaengine-com
tags:
- Bitcoin
- DCA
- Calculator
- Finance
- Cryptocurrency
website: https://btcdcaengine.com/
---
