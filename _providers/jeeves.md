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
- group: company
  title: ''
  type: Website
  url: https://www.tryjeeves.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tryjeeves.com/blog
- group: operate
  title: ''
  type: Support
  url: https://jeeves.zendesk.com/hc/en-gb
- group: start
  title: ''
  type: SignUp
  url: https://flows.jeev.es/onboarding
- group: start
  title: ''
  type: Login
  url: https://prod.jeev.es/client/web/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.tryjeeves.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.tryjeeves.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tryjeeves.com/
- group: auth
  title: ''
  type: Security
  url: https://www.tryjeeves.com/security
- group: auth
  href: https://artifacts.apis.io/jeeves/security/jeeves-trust-center.yml
  title: Trust center (SOC 2 Type 2, PCI DSS v4.0.1)
  type: TrustCenter
  url: security/jeeves-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jeeves/security/jeeves-vulnerability-disclosure.yml
  title: Responsible disclosure
  type: VulnerabilityDisclosure
  url: security/jeeves-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jeeves/security/jeeves-domain-security.yml
  title: Domain security posture (TLS/HSTS/DNSSEC/CAA/SPF/DMARC)
  type: DomainSecurity
  url: security/jeeves-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/jeeves/terms/jeeves-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jeeves-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jeeves/privacy/jeeves-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jeeves-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jeeves/eligibility/jeeves-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jeeves-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jeeves/ai-preferences/jeeves-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jeeves-ai-preferences.yml
created: '2026-07-17'
description: Jeeves is a global financial platform for cross-border businesses, combining corporate cards (physical and virtual with spend controls and cashback), automated expense management with approval flows and policy enforcement, cross-border payments and transfers to 150+ countries in 40+ currencies, instant and stablecoin-based settlement, non-dilutive corporate credit, and AI-driven spend insights. Jeeves operates across Brazil, Colombia, Mexico, Canada, the USA, the UK, and the European Union, serving globally operating companies. Backed by a16z and CRV, the company is tracked in the API Evangelist network; no public developer API or documentation surface was found at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jeeves.png
layout: provider
modified: '2026-07-19'
name: Jeeves
nav: Providers
network: true
overview: 'Jeeves is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Corporate Cards, Expense Management, and Cross-Border Payments.


  Jeeves'' developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jeeves/jeeves-2026-07-25T223123.png
security:
- kind: domain-security
  name: Jeeves Domain Security
  slug: jeeves-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Jeeves Vulnerability Disclosure
  slug: jeeves-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Jeeves Trust Center
  slug: jeeves-trust-center
  summary_line: SOC 2 Type 2, PCI DSS v4.0.1
slug: jeeves
tags:
- Company
- Fintech
- Corporate Cards
- Expense Management
- Cross-Border Payments
- Spend Management
- Global Payments
- Stablecoins
- Financial Services
- Corporate Credit
website: https://www.tryjeeves.com/
---
