---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'First Digital''s RESTful API suite for programmatic access to its trust and custody data and services. The provider''s product page describes seven capability areas: client onboarding (business and indi'
  name: Open Trust APIs
  slug: first-digital-trust-open-trust-apis
artifact_total: 7
asyncapis:
- description: ''
  name: First Digital Trust Webhooks
  slug: first-digital-trust-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://1stdigital.com/
- group: docs
  title: ''
  type: Documentation
  url: https://1stdigital.com/open-trust-apis/
- group: operate
  title: ''
  type: Support
  url: https://helpdesk.1stdigital.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.1stdigital.com/kb
- group: start
  title: ''
  type: Login
  url: https://portal.1stdigital.com/
- group: company
  title: ''
  type: Blog
  url: https://1stdigital.com/news-and-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://1stdigital.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://1stdigital.com/legal-and-regulatory/acceptable-use-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://1stdigital.com/legal-and-regulatory/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://1stdigital.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://1stdigital.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://1stdigital.com/legal-and-regulatory/
- group: auth
  href: https://artifacts.apis.io/first-digital-trust/security/first-digital-trust-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/first-digital-trust-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/first-digital-trust/security/first-digital-trust-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/first-digital-trust-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/first-digital-trust/security/first-digital-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-digital-trust-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/first-digital-trust/well-known/first-digital-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/first-digital-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/first-digital-trust/well-known/first-digital-trust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-digital-trust-well-known.yml
- group: design
  href: https://artifacts.apis.io/first-digital-trust/conformance/first-digital-trust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/first-digital-trust-conformance.yml
- group: build
  href: https://artifacts.apis.io/first-digital-trust/packages/first-digital-trust-packages.yml
  title: ''
  type: Packages
  url: packages/first-digital-trust-packages.yml
- group: commercial
  href: https://artifacts.apis.io/first-digital-trust/plans/first-digital-trust-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/first-digital-trust-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/first-digital-trust/rate-limits/first-digital-trust-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/first-digital-trust-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/first-digital-trust/llms/first-digital-trust-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/first-digital-trust-llms.txt
- group: commercial
  href: https://artifacts.apis.io/first-digital-trust/terms/first-digital-trust-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-digital-trust-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-digital-trust/privacy/first-digital-trust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-digital-trust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/first-digital-trust/compliance/first-digital-trust-compliance.yml
  title: ''
  type: Attestations
  url: compliance/first-digital-trust-compliance.yml
- group: other
  href: https://artifacts.apis.io/first-digital-trust/eligibility/first-digital-trust-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-digital-trust-eligibility.yml
coverage:
  checked: '2026-08-12'
  detail: First Digital markets "Open Trust APIs" with seven named capability areas (onboarding, KYC/AML, account information, instruction initiation, reporting, webhooks, SSO) but the product page carries no reference, no base URL, no signup and no spec — its only call to action is "Become a Client"; the client portal is Microsoft Entra sign-in and the public help center holds only end-user Client Portal articles.
  evidence:
  - status: 403
    url: https://1stdigital.com/open-trust-apis/
  - status: 200
    url: https://helpdesk.1stdigital.com/kb
  - status: 403
    url: https://portal.1stdigital.com/openapi.json
  - status: 404
    url: https://helpdesk.1stdigital.com/openapi.json
  - status: 200
    url: https://1stdigital.com/.well-known/security.txt
  reason: sales-gate
  state: gated
created: '2026-08-12'
description: First Digital Trust Limited (trading as First Digital) is a Hong Kong-headquartered, technology-driven trust and custody institution serving the digital asset industry — blockchain startups, money service businesses, exchanges and token issuers. It provides multi-asset trust and custody across major fiat currencies, digital assets and securities, plus fiat gateways, settlement and clearing, payments rails, accounting and compliance infrastructure. It markets a developer-facing product, "Open Trust APIs" — an industry-standard RESTful API suite covering client onboarding, KYC/AML data access, account information, instruction initiation, reporting, webhooks and an SSO authentication service — but publishes no public developer portal, API reference or machine-readable specification; API access is reached through a client relationship. The firm is licensed as a Trust or Company Service Provider in Hong Kong (TC006771) and registered under section 78(1) of the Trustee Ordinance (Cap.
  29), and is SOC 1 Type 2, SOC 2 Type 2 and ISO 27001 certified.
image: https://cdn.1stdigital.com/brand/favicon.png
layout: provider
modified: '2026-08-12'
name: First Digital Trust
nav: Providers
network: true
overview: 'First Digital Trust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Assets, Custody, Trust Services, and Financial Services.


  The First Digital Trust catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  First Digital Trust''s developer surface includes documentation, support, engineering blog, and 23 more developer resources.'
plans:
- name: First Digital Trust Plans Pricing
  plan_count: 0
  slug: first-digital-trust-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: First Digital Trust Rate Limits
  slug: first-digital-trust-rate-limits
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 20.4
      score: 26.2
      weight: 0.15
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.09
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 36.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-digital-trust/first-digital-trust-2026-09-02T145519.png
security:
- kind: domain-security
  name: First Digital Trust Domain Security
  slug: first-digital-trust-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: First Digital Trust Vulnerability Disclosure
  slug: first-digital-trust-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: First Digital Trust Trust Center
  slug: first-digital-trust-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001, CSA STAR Level 1 (Self-Assessment)
slug: first-digital-trust
tags:
- Company
- Digital Assets
- Custody
- Trust Services
- Financial Services
- Banking
- Payments
- Compliance
- Cryptocurrency
- Hong Kong
website: https://1stdigital.com/
---
