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
- group: company
  title: ''
  type: BlogRSS
  url: https://nitra.com/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.nitra.com/
- group: start
  title: ''
  type: Login
  url: https://app.nitra.com
- group: start
  title: ''
  type: SignUp
  url: https://calendly.com/d/cmkp-6mq-npx/meeting-with-nitra
- group: operate
  title: ''
  type: Support
  url: https://nitra-knowledge-base.help.usepylon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.nitra.com/files/terms-of-use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.nitra.com/files/privacy-policy.pdf
- group: auth
  href: https://artifacts.apis.io/nitra/security/nitra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nitra-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.vanta.com/nitra.com/trust/dve4hcpeu3lrp6gntgr3k1
- group: auth
  href: https://artifacts.apis.io/nitra/security/nitra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitra-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nitra/terms/nitra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nitra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nitra/privacy/nitra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nitra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nitra/compliance/nitra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nitra-compliance.yml
- group: other
  href: https://artifacts.apis.io/nitra/eligibility/nitra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nitra-eligibility.yml
created: '2026-07-17'
description: Nitra is an integrated financial and operational platform — an "operating system" — for independent medical practices, unifying business banking, spend management, payments, accounting, capital, and front-desk automation in one system. Its core products include the Nitra Card (a Visa business card with cashback and vendor pricing), NitraMart (a medical-supplies marketplace), BillPay payment processing, accounting integrations (QuickBooks, Nextech), Trina (an AI assistant for phone reception and invoice matching), and capital products such as lending, equipment financing, and insurance factoring. Nitra primarily serves eye care, aesthetics, dental specialty, and fertility practices as well as multi-site groups. The company is SOC 2 Type II certified and HIPAA-aware, holds funds at FDIC-insured banks, and is backed by a16z and Pantera Capital. Nitra publishes no public developer API, SDK, or developer portal as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nitra.png
layout: provider
modified: '2026-10-06'
name: Nitra
nav: Providers
network: true
overview: 'Nitra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Healthcare, Fintech, and Banking.


  Nitra''s developer surface includes signup flow, support, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nitra/nitra-2026-08-07T185342.png
security:
- kind: domain-security
  name: Nitra Domain Security
  slug: nitra-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Nitra Trust Center
  slug: nitra-trust-center
  summary_line: SOC 2 Type II
slug: nitra
tags:
- Company
- Financial Services
- Healthcare
- Fintech
- Banking
- Payments
- Practice Management
- Spend Management
website: https://www.nitra.com/
---
