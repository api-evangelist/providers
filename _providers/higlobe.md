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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/higlobe/security/higlobe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/higlobe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/higlobe/security/higlobe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/higlobe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/higlobe/security/higlobe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/higlobe-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/higlobe/llms/higlobe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/higlobe-llms.txt
- group: company
  title: ''
  type: Website
  url: https://higlobe.com
- group: commercial
  title: ''
  type: Pricing
  url: https://higlobe.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://higlobe.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://higlobe.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://higlobe.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://higlobe.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://higlobe.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.higlobe.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://higlobe.com/webapp/en/sign-up
- group: start
  title: ''
  type: Login
  url: https://higlobe.com/webapp/en/login
- group: commercial
  href: https://artifacts.apis.io/higlobe/terms/higlobe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/higlobe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/higlobe/privacy/higlobe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/higlobe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/higlobe/compliance/higlobe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/higlobe-compliance.yml
- group: other
  href: https://artifacts.apis.io/higlobe/eligibility/higlobe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/higlobe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/higlobe/ai-preferences/higlobe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/higlobe-ai-preferences.yml
created: '2026-07-17'
description: Higlobe is a regulated cross-border money transfer service that lets freelancers, independent contractors, and businesses receive international payments from clients in the United States and the European Union. Members open a USD or EUR receiving account, share a payment request or account details with their payer, and withdraw funds to a local bank account with near-instant, 24/7 settlement at a flat, low cost. The platform also offers a Visa Signature card, a yield on account balances, and payer-facing payment requests. Higlobe is registered as a Money Service Business (MSB) with FinCEN under the U.S. Department of the Treasury and publishes a SOC 2 Type 2 / SOC 3 security posture. Higlobe is a consumer/business fintech product and does not currently publish a public developer API, OpenAPI, SDK, or developer portal; this profile captures its public identity, security, and commercial surface. Backed by Battery Ventures; added to the API Evangelist network for enrichment.
image: https://cdn.prod.website-files.com/63e626d88ff2d64582912f42/6477b61f90cb9f9fa91d9586_higlobe-global-transfers-share-image.png
layout: provider
modified: '2026-07-19'
name: Higlobe
nav: Providers
network: true
overview: 'Higlobe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Money Transfer, and Remittances.


  Higlobe''s developer surface includes pricing, engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 21.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/higlobe/higlobe-2026-08-07T181807.png
security:
- kind: domain-security
  name: Higlobe Domain Security
  slug: higlobe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Higlobe Vulnerability Disclosure
  slug: higlobe-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Higlobe Trust Center
  slug: higlobe-trust-center
  summary_line: SOC 2, GDPR
slug: higlobe
tags:
- Company
- Payments
- Cross-Border Payments
- Money Transfer
- Remittances
- Fintech
- Financial Services
- Freelancers
- Receiving Accounts
website: https://higlobe.com
---
