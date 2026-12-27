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
api_count: 1
apis:
- description: Help Center provides documentation for Carats & Cake platform features and usage.
  name: Carats & Cake API
  slug: carats-cake-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/carats-cake/vendors/carats-cake-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carats-cake-vendors.yml
- group: agent
  href: https://artifacts.apis.io/carats-cake/llms/carats-cake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carats-cake-llms.txt
- group: other
  href: https://artifacts.apis.io/carats-cake/hosts/carats-cake-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carats-cake-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caratsandcake.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caratsandcake.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.caratsandcake.com/getting-started/gNQTULGkmKtSpqJF9F4eF2
- group: docs
  title: ''
  type: Documentation
  url: https://help.caratsandcake.com/
- group: auth
  href: https://artifacts.apis.io/carats-cake/security/carats-cake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carats-cake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caratsandcake.com/
- group: commercial
  href: https://artifacts.apis.io/carats-cake/terms/carats-cake-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carats-cake-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carats-cake/privacy/carats-cake-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carats-cake-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carats-cake/eligibility/carats-cake-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carats-cake-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carats-cake/ai-preferences/carats-cake-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carats-cake-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carats-cake/data-license/carats-cake-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carats-cake-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Help Center pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://help.caratsandcake.com/getting-started/gNQTULGkmKtSpqJF9F4eF2
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Carats & Cake is a wedding industry platform that connects couples with vendors, venues, and inspiration. It offers a searchable directory of wedding professionals, showcases featured weddings, and provides tools for planning, budgeting, and vendor management. The site serves both engaged couples looking for services and vendors seeking exposure, fostering a community around wedding planning and execution.
image: https://caratsandcake.com/_images/utility/Carats-and-Cake-fb.jpg
layout: provider
modified: '2026-10-06'
name: Carats & Cake
nav: Providers
network: true
overview: 'Carats & Cake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wedding, Marketplace, Vendors, Planning, and Community.


  Carats & Cake''s developer surface includes getting-started guide, documentation, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carats-cake/carats-cake-2026-11-03T123239.png
security:
- kind: domain-security
  name: Carats & Cake Domain Security
  slug: carats-cake-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carats-cake
tags:
- Wedding
- Marketplace
- Vendors
- Planning
- Community
website: https://caratsandcake.com/
---
