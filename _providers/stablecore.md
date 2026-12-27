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
  url: https://stablecore.com
- group: company
  title: ''
  type: Blog
  url: https://stablecore.com/blog
- group: operate
  title: ''
  type: Support
  url: https://stablecore.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stablecore.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stablecore.com/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stablecore/
- group: auth
  href: https://artifacts.apis.io/stablecore/security/stablecore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stablecore-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stablecore/terms/stablecore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stablecore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stablecore/privacy/stablecore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stablecore-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/stablecore/ai-preferences/stablecore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stablecore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stablecore/data-license/stablecore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stablecore-data-license.yml
created: '2026-07-17'
description: Stablecore provides digital-asset banking infrastructure that lets banks and credit unions offer stablecoins, tokenized deposits, digital-asset accounts and exchange, and digital-asset-based lending inside their existing core, digital-banking and compliance stacks. The platform targets cross-border payments, treasury management, digital-asset investing, crypto on/off-ramps and stablecoin sponsor banking, with a multi-provider design intended to avoid vendor lock-in and built-in compliance tooling. Stablecore is SOC 2 compliant and an ABA Partner Network member; investors include Coinbase Ventures, Norwest Venture Partners and Bank of Utah. As of this enrichment pass the company publishes a marketing and product site plus a blog, but no public developer portal, API documentation, OpenAPI, SDKs or GitHub organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stablecore.png
layout: provider
modified: '2026-07-21'
name: Stablecore
nav: Providers
network: true
overview: 'Stablecore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Banking, Fintech, and Stablecoins.


  Stablecore''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stablecore/stablecore-2026-09-02T160659.png
security:
- kind: domain-security
  name: Stablecore Domain Security
  slug: stablecore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stablecore
tags:
- Company
- Financial Services
- Banking
- Fintech
- Stablecoins
- Digital Assets
- Tokenization
- Blockchain
- Payments
website: https://stablecore.com
---
