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
  url: https://www.keychain.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keychain.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keychain.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.keychain.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.keychain.com/k/b
- group: auth
  href: https://artifacts.apis.io/keychain-logisitics/security/keychain-logisitics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keychain-logisitics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/keychain-logisitics/terms/keychain-logisitics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keychain-logisitics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keychain-logisitics/privacy/keychain-logisitics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keychain-logisitics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keychain-logisitics/eligibility/keychain-logisitics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keychain-logisitics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keychain-logisitics/ai-preferences/keychain-logisitics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keychain-logisitics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/keychain-logisitics/data-license/keychain-logisitics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keychain-logisitics-data-license.yml
created: '2026-07-17'
description: Keychain is an AI-powered operating system and network for the consumer packaged goods (CPG) industry, connecting brands and retailers with the contract manufacturers, co-packers, and suppliers that make their products. The platform lets CPG brands discover and match with vetted manufacturing partners, manage sourcing and production relationships, and streamline the supplier-discovery workflow that has traditionally been manual and relationship-driven. Backed by Andreessen Horowitz (a16z), Keychain was added to the API Evangelist network as a company profile surfaced from the a16z venture portfolio. As of this enrichment pass Keychain publishes a marketing and product web presence at keychain.com but does not expose a public developer program, API reference, or machine-readable API discovery surface (no developer/API subdomain, no /.well-known catalog, no llms.txt).
image: https://www.keychain.com/favicon48x48.ico
layout: provider
modified: '2026-07-19'
name: Keychain
nav: Providers
network: true
overview: 'Keychain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Packaged Goods, Manufacturing, Contract Manufacturing, and Supply Chain.


  Keychain''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keychain-logisitics/keychain-logisitics-2026-07-25T223652.png
security:
- kind: domain-security
  name: Keychain Domain Security
  slug: keychain-logisitics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keychain-logisitics
tags:
- Company
- Consumer Packaged Goods
- Manufacturing
- Contract Manufacturing
- Supply Chain
- Marketplace
- Artificial Intelligence
website: https://www.keychain.com
---
