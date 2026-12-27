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
- group: agent
  href: https://artifacts.apis.io/onequince-com/llms/onequince-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onequince-com-llms.txt
- group: other
  href: https://artifacts.apis.io/onequince-com/hosts/onequince-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onequince-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/onequince-com/vendors/onequince-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onequince-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quince.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.quince.com/security/vulnerability-disclosure-policy?trafficSource=footer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quince.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.quince.com/log-in
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.onequince.com/
- group: auth
  href: https://artifacts.apis.io/onequince-com/security/onequince-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onequince-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onequince.com/
- group: commercial
  href: https://artifacts.apis.io/onequince-com/terms/onequince-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onequince-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onequince-com/privacy/onequince-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onequince-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onequince-com/eligibility/onequince-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onequince-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onequince-com/ai-preferences/onequince-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onequince-com-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.onequince.com/mcp
  - status: 403
    url: https://apidocs.onequince.com/mcp
  - status: 200
    url: https://www.onequince.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: 'Quince is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by insight-partners) and added to the network as a stub for full-pipeline profiling.'
image: https://images.quince.com/3jTOPmgGrtpxP7ZYUJJfds/31eaa48e7392a7e1c154bbe305e4f267/Rectangle_1380.jpg?fm=webP&q=90&w=1600
layout: provider
modified: '2026-10-22'
name: Quince
nav: Providers
network: true
overview: 'Quince is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Furniture, Accessories, Gifts, Corporate Gifting, and White Label.


  Quince''s developer surface includes documentation and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/onequince-com/onequince-com-2026-11-03T140608.png
security:
- kind: domain-security
  name: Quince Domain Security
  slug: onequince-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onequince-com
tags:
- Furniture
- Accessories
- Gifts
- Corporate Gifting
- White Label
website: https://www.onequince.com/
---
