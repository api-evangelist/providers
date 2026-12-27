---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/lemfi/security/lemfi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lemfi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lemfi/conformance/lemfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lemfi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lemfi/conformance/lemfi-conformance.yml
  title: ''
  type: Compliance
  url: conformance/lemfi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lemfi/llms/lemfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lemfi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lemfi/plans/lemfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lemfi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lemfi/rate-limits/lemfi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lemfi-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/lemfi/security/lemfi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lemfi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lemfi/security/lemfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lemfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lemfi.com/en-us/
- group: company
  title: ''
  type: Blog
  url: https://blog.lemfi.com/
- group: operate
  title: ''
  type: Support
  url: https://lemfi.com/en-us/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.lemfi.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lemfi.com/en-us/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lemfi.com/en-us/legal/mobile-privacy
- group: auth
  title: ''
  type: Security
  url: https://lemfi.com/en-us/legal/vulnerability-disclosure-policy
- group: commercial
  href: https://artifacts.apis.io/lemfi/terms/lemfi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lemfi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lemfi/privacy/lemfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lemfi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lemfi/compliance/lemfi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lemfi-compliance.yml
- group: other
  href: https://artifacts.apis.io/lemfi/eligibility/lemfi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lemfi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lemfi/ai-preferences/lemfi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lemfi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lemfi/data-license/lemfi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lemfi-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: LemFi is a consumer remittance app with no developer program at all — api., developer., developers., docs., business., partner. and sandbox..lemfi.com do not resolve in DNS, /en-us/developers and /en-us/api 404 on the Nuxt site, no GitHub organisation exists (github.com/lemfi is an unrelated individual), and no npm, PyPI, RubyGems or Packagist package is published; the only LemFi-controlled API host, api.lemonade.finance, is the private AWS API Gateway behind the mobile apps and answers 403 "Missing Authentication Token" on every path.
  evidence:
  - status: 404
    url: https://lemfi.com/en-us/developers
  - status: 404
    url: https://lemfi.com/en-us/api
  - status: 403
    url: https://api.lemonade.finance/openapi.json
  - status: 404
    url: https://lemfi.com/.well-known/agent-card.json
  - status: 404
    url: https://lemfi.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'LemFi (formerly Lemonade Finance) is a London-headquartered cross-border payments and remittance fintech built for immigrant communities, operating as a regulated Electronic Money Institution in the UK and as a FinCEN-registered money services business in the US through Pomelo Two US LLC (NMLS 2523778). Its consumer mobile apps let customers hold multi-currency balances, receive local bank details in their country of residence, request money, buy eSIM data, and send international transfers to 30+ receive markets across Africa, Asia, Europe and Latin America via direct integrations with tier-1 local banks. LemFi is a consumer-app company: as of this profile it publishes no developer portal, no public API reference, no OpenAPI or other machine-readable contract, no SDKs and no sandbox. What it does publish publicly is a Secureframe-hosted trust center naming SOC 2 Type II, PCI DSS Level 1, ISO 27001 and GDPR, and a formal vulnerability disclosure policy run through Inspectiv.'
image: https://lemfi.com/banner-bg.jpg
layout: provider
modified: '2026-08-25'
name: LemFi
nav: Providers
network: true
overview: 'LemFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Payments, and Remittances.


  LemFi''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: LemFi Plans Pricing
  plan_count: 0
  slug: lemfi-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: LemFi Rate Limits
  slug: lemfi-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 19.5
      score: 35.3
      weight: 0.15
    base: 20.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lemfi/lemfi-2026-10-11T191103.png
security:
- kind: domain-security
  name: LemFi Domain Security
  slug: lemfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LemFi Vulnerability Disclosure
  slug: lemfi-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: LemFi Trust Center
  slug: lemfi-trust-center
  summary_line: SOC 2 Type II, PCI DSS, ISO 27001, GDPR
slug: lemfi
tags:
- Company
- Financial Services
- Fintech
- Payments
- Remittances
- Cross-Border Payments
- Money Transfer
- Consumer Finance
- Mobile Banking
- eSIM
website: https://lemfi.com/en-us/
---
