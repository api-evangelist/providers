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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://muffintech.ai/press
- group: company
  title: ''
  type: Website
  url: https://muffintech.ai/
- group: start
  title: ''
  type: Login
  url: https://muffin-app.de
- group: operate
  title: ''
  type: Support
  url: https://muffintech.ai/en/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://muffintech.ai/en/datenschutz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://muffintech.ai/en/terms
- group: auth
  title: ''
  type: Compliance
  url: https://muffintech.ai/en/safety
- group: auth
  href: https://artifacts.apis.io/muffintech/security/muffintech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/muffintech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/muffintech/security/muffintech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muffintech-domain-security.yml
- group: other
  href: https://artifacts.apis.io/muffintech/privacy/muffintech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/muffintech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/muffintech/compliance/muffintech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/muffintech-compliance.yml
created: '2026-07-17'
description: muffintech is a Berlin-based InsurTech building generative AI purpose-trained for the insurance industry. Its conversational assistant, muffinGPT, is pre-trained on 30,000+ insurance conversations and passed the German 34D broker certification exam, supporting insurers, brokers, and broker pools across sales enablement, lead generation and direct sales, and after-sales service (contract inquiries, claims reporting, cross-selling). The platform is modular and customizable, with a privacy-first architecture hosted on Microsoft Azure in Frankfurt, Germany, and is ISO 27001:2022 certified and GDPR compliant. muffintech raised EUR 3.5M in 2025 to scale its AI-driven insurance solutions. This profile is maintained in the API Evangelist network; muffintech does not currently publish a public developer API surface (no docs, OpenAPI, or SDKs found as of this enrichment pass).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/muffintech.png
layout: provider
modified: '2026-10-06'
name: muffintech
nav: Providers
network: true
overview: 'muffintech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Artificial Intelligence, and Generative AI.


  muffintech''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/muffintech/muffintech-2026-08-07T184432.png
security:
- kind: domain-security
  name: muffintech Domain Security
  slug: muffintech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: muffintech Trust Center
  slug: muffintech-trust-center
  summary_line: ISO 27001:2022, GDPR
slug: muffintech
tags:
- Company
- Insurance
- Insurtech
- Artificial Intelligence
- Generative AI
- Conversational AI
- Chatbots
- Germany
website: https://muffintech.ai/
---
