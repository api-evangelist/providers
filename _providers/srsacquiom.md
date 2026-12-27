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
  type: Website
  url: https://www.srsacquiom.com
- group: operate
  title: ''
  type: Support
  url: https://www.srsacquiom.com/support-faq/
- group: company
  title: ''
  type: Blog
  url: https://www.srsacquiom.com/our-insights/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.srsacquiom.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.srsacquiom.com/privacy/
- group: auth
  href: https://artifacts.apis.io/srsacquiom/security/srsacquiom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/srsacquiom-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.srsacquiom.com/security/
- group: auth
  href: https://artifacts.apis.io/srsacquiom/security/srsacquiom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/srsacquiom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/srsacquiom/terms/srsacquiom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/srsacquiom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/srsacquiom/privacy/srsacquiom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/srsacquiom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/srsacquiom/compliance/srsacquiom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/srsacquiom-compliance.yml
- group: other
  href: https://artifacts.apis.io/srsacquiom/eligibility/srsacquiom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/srsacquiom-eligibility.yml
created: '2026-07-17'
description: SRS Acquiom provides deal management solutions for mergers & acquisitions and loan agency transactions, operating across the entire deal lifecycle. Its services span pre-closing tax and accounting advisory, closing-phase escrow, payment disbursement and shareholder solicitation, and post-closing shareholder representation, alongside loan agency roles (administrative, collateral, and facility agent). SRS Acquiom delivers these through digital dashboards and platforms for deal transparency, backed by affiliate broker-dealer Acquiom Financial LLC (FINRA/SIPC). The company was surfaced as a portfolio company of Norwest Venture Partners. No public developer API, SDK, or developer portal is currently exposed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/srsacquiom.png
layout: provider
modified: '2026-07-21'
name: SRS Acquiom
nav: Providers
network: true
overview: 'SRS Acquiom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mergers and Acquisitions, Financial Services, Escrow, and Payments.


  SRS Acquiom''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/srsacquiom/srsacquiom-2026-09-02T160648.png
security:
- kind: domain-security
  name: SRS Acquiom Domain Security
  slug: srsacquiom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SRS Acquiom Trust Center
  slug: srsacquiom-trust-center
  summary_line: SOC 2, SOC 3
slug: srsacquiom
tags:
- Company
- Mergers and Acquisitions
- Financial Services
- Escrow
- Payments
- Loan Agency
- Fintech
website: https://www.srsacquiom.com
---
