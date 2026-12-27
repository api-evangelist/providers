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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.merchante.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.merchante.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.merchante.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.merchante.com/developer-portal
- group: agent
  href: https://artifacts.apis.io/merchante/llms/merchante-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merchante-llms.txt
- group: agent
  href: https://artifacts.apis.io/merchante/well-known/merchante-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merchante-well-known.yml
- group: other
  href: https://artifacts.apis.io/merchante/hosts/merchante-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merchante-hosts.yml
- group: other
  href: https://artifacts.apis.io/merchante/vendors/merchante-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merchante-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.merchante.com/
- group: auth
  href: https://artifacts.apis.io/merchante/security/merchante-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merchante-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merchante.com/
- group: other
  href: https://artifacts.apis.io/merchante/privacy/merchante-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/merchante-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.merchante.com/
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: MerchantE provides modern acquiring solutions for ISVs, PayFacs, ISOs, and merchants, powered by human insight. It offers a modern payment infrastructure built for builders, enabling faster integration and trusted transaction processing across multiple channels.
image: https://www.merchante.com/og-image.jpg
layout: provider
modified: '2026-10-26'
name: MerchantE
nav: Providers
network: true
overview: 'MerchantE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Acquiring.


  MerchantE''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 5.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.19
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merchante/merchante-2026-11-03T135501.png
security:
- kind: domain-security
  name: MerchantE Domain Security
  slug: merchante-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: merchante
tags:
- Company
- Payments
- Fintech
- Acquiring
website: https://www.merchante.com/
---
