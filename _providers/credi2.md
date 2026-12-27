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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/credi2/security/credi2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credi2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.credi2.com
- group: company
  title: ''
  type: Blog
  url: https://www.credi2.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.credi2.com/company/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.credi2.com/privacy
- group: auth
  href: https://artifacts.apis.io/credi2/security/credi2-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credi2-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.credi2.com/legals/vulnerability-disclosure-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.credi2.com
- group: design
  href: https://artifacts.apis.io/credi2/conformance/credi2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credi2-conformance.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/credi2-gmbh/
- group: other
  href: https://artifacts.apis.io/credi2/privacy/credi2-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credi2-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credi2/compliance/credi2-compliance.yml
  title: ''
  type: Attestations
  url: compliance/credi2-compliance.yml
created: '2026-07-17'
description: Credi2 GmbH is a Vienna, Austria based fintech that operates a white-label, cloud-native embedded lending platform enabling banks, card issuers, and merchants to launch Buy Now Pay Later (BNPL) and installment financing products under their own brand. The modular platform covers five financing products - pay per invoice (14-day BNPL), split pay (3-12 month installments up to EUR 5,000), installment loans (up to EUR 50,000 over 84 months), revolving credit lines, and subscription financing - and handles the full lifecycle including core banking operations, credit and risk management, servicing, and collections. Use cases span eCommerce and point-of-sale financing, subscription payments, installment-on-cards, and cash loans, with omni-channel integration and go-live in weeks. Credi2 is ISO 27001 and ISO 27701 certified and is backed by Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/credi2.png
layout: provider
modified: '2026-07-18'
name: Credi2
nav: Providers
network: true
overview: 'Credi2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded Finance, Lending, Buy Now Pay Later, and Installments.


  Credi2''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 20.4
      score: 21.4
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/credi2/credi2-2026-07-25T210713.png
security:
- kind: domain-security
  name: Credi2 Domain Security
  slug: credi2-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Credi2 Vulnerability Disclosure
  slug: credi2-vulnerability-disclosure
  summary_line: contact published
slug: credi2
tags:
- Company
- Embedded Finance
- Lending
- Buy Now Pay Later
- Installments
- Fintech
- Banking
- Card Issuing
- Credit
website: https://www.credi2.com
---
