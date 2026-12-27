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
  url: https://www.plink.ai
- group: start
  title: Plink Business Portal
  type: Portal
  url: https://business.plink.ai/
- group: start
  title: Plink Consumer Enrollment
  type: SignUp
  url: https://go.plink.at/welcome
- group: operate
  title: Plink FAQ
  type: Support
  url: https://www.plink.ai/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plink.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plink.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/plink/security/plink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plink-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/plink/terms/plink-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plink-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plink/privacy/plink-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plink-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/plink/data-license/plink-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plink-data-license.yml
created: '2026-07-17'
description: Plink is a personalized commerce and card-linking platform that turns everyday payment transactions into intelligent, permission-based savings and engagement experiences for banks, merchants, and consumers. Its technology enriches transactions in real time, applying business rules and automated actions across payments, digital banking, and customer engagement, and exposes an API that lets any payment network make its transactions "smart" while keeping consumers anonymous. Plink says it has personalized over 700 million transactions and reaches 350+ banks, hundreds of thousands of merchants, and 10+ million consumers through an invitation-only network. The company operates a merchant/business portal and a consumer savings program (Fancoins) built on a PCI-compliant, tokenized card-linking structure.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/plink.png
layout: provider
modified: '2026-07-20'
name: Plink
nav: Providers
network: true
overview: 'Plink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Card Linking, Personalization, and Commerce.


  Plink''s developer surface includes developer portal, signup flow, support, and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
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
screenshot: https://apis.io/screenshots/plink/plink-2026-09-02T151520.png
security:
- kind: domain-security
  name: Plink Domain Security
  slug: plink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plink
tags:
- Company
- Payments
- Card Linking
- Personalization
- Commerce
- Rewards
- Banking
- Fintech
website: https://www.plink.ai
---
