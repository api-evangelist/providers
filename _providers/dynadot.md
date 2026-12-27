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
  href: https://artifacts.apis.io/dynadot/llms/dynadot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dynadot-llms.txt
- group: other
  href: https://artifacts.apis.io/dynadot/hosts/dynadot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dynadot-hosts.yml
- group: other
  href: https://artifacts.apis.io/dynadot/vendors/dynadot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dynadot-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.dynadot.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.dynadot.com/domain/security
- group: company
  title: ''
  type: Blog
  url: https://www.dynadot.com/blog
- group: auth
  href: https://artifacts.apis.io/dynadot/security/dynadot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dynadot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dynadot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dynadot.com/domain/api-commands
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dynadot.com/help/pricing-payment
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dynadot.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/dynadot/terms/dynadot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dynadot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dynadot/eligibility/dynadot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dynadot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dynadot/ai-preferences/dynadot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dynadot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dynadot/data-license/dynadot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dynadot-data-license.yml
coverage:
  checked: '2026-10-27'
  detail: The API documentation page is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.dynadot.com/domain/api-commands
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Dynadot is a domain registrar and marketplace offering domain registration, transfer, aftermarket auctions, bulk search, and related services. It provides tools for domain management, DNS configuration, SSL certificates, and website building, serving over a million customers worldwide.
layout: provider
modified: '2026-10-27'
name: Dynadot
nav: Providers
network: true
overview: 'Dynadot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domain Registrar, Marketplace, DNS Management, and SSL.


  Dynadot''s developer surface includes support, engineering blog, documentation, pricing, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 18.4
      score: 10.4
      weight: 0.15
    base: 15.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dynadot/dynadot-2026-11-03T131137.png
security:
- kind: domain-security
  name: Dynadot Domain Security
  slug: dynadot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dynadot
tags:
- Company
- Domain Registrar
- Marketplace
- DNS Management
- SSL
website: https://dynadot.com/
---
