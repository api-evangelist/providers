---
access_model:
  confidence: low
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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/credit-genie/plans/credit-genie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credit-genie-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/credit-genie/rate-limits/credit-genie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/credit-genie-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.creditgenie.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.creditgenie.com
- group: operate
  title: ''
  type: Support
  url: https://creditgenie.zendesk.com/hc/en-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creditgenie.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creditgenie.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CreditGenie
- group: auth
  title: ''
  type: Security
  url: https://creditgenie.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/credit-genie/well-known/credit-genie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/credit-genie-security.txt
- group: agent
  href: https://artifacts.apis.io/credit-genie/well-known/credit-genie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/credit-genie-well-known.yml
- group: auth
  href: https://artifacts.apis.io/credit-genie/security/credit-genie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/credit-genie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/credit-genie/security/credit-genie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credit-genie-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/credit-genie/llms/credit-genie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credit-genie-llms.txt
- group: other
  title: Forge Global listing
  type: SecondaryMarket
  url: https://forgeglobal.com/credit-genie_stock/
- group: commercial
  href: https://artifacts.apis.io/credit-genie/terms/credit-genie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credit-genie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credit-genie/privacy/credit-genie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credit-genie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credit-genie/eligibility/credit-genie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/credit-genie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/credit-genie/ai-preferences/credit-genie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/credit-genie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/credit-genie/data-license/credit-genie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/credit-genie-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Credit Genie ships only the consumer Cash Boost / Money Manager mobile app — there is no developer subdomain at all (api., developer. and docs.creditgenie.com return NXDOMAIN), the marketing host 404s /openapi.json, /swagger.json, /api-docs and /llms.txt, the first-party GitHub org github.com/CreditGenie holds zero public repositories, and the only machine-readable document the company serves anywhere is its RFC 9116 security.txt.
  evidence:
  - status: 0
    url: https://api.creditgenie.com/openapi.json
  - status: 404
    url: https://www.creditgenie.com/openapi.json
  - status: 404
    url: https://www.creditgenie.com/llms.txt
  - status: 404
    url: https://creditgenie.com/.well-known/api-catalog
  - status: 200
    url: https://creditgenie.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-08-11'
description: 'Credit Genie is a consumer fintech operated by Creditly Corp. (Wilmington, Delaware, founded 2019) that runs a mobile-first money app for people living between paychecks. Its Cash Boost product advances $10-$150 with no interest and no hard credit check, funded against a linked bank account rather than a credit score, while Money Manager layers spending tracking, cash-flow prediction and subscription detection on top of that same bank connection. A Line of Credit product and AskGenie, an AI financial assistant, are in early access. Creditly Corp. is registered with the California DFPI under the CCFPL (registration 04-CCFPL-1956127-3514680) and has raised roughly $21M from Fortress Investment Group, Khosla Ventures, Sutter Hill Ventures, Tippet Venture Partners and Gabriel Investments. Credit Genie is a direct-to-consumer app company: it publishes no public API, developer portal, or machine-readable contract of any kind.'
image: https://creditgenie.com/images/app-logo.png
layout: provider
modified: '2026-08-11'
name: Credit Genie
nav: Providers
network: true
overview: 'Credit Genie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Consumer Finance, and Lending.


  Credit Genie''s developer surface includes signup flow, support, and 18 more developer resources.'
plans:
- name: Credit Genie Plans Pricing
  plan_count: 0
  slug: credit-genie-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Credit Genie Rate Limits
  slug: credit-genie-rate-limits
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 16.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.42
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Credit Genie Domain Security
  slug: credit-genie-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Credit Genie Vulnerability Disclosure
  slug: credit-genie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: credit-genie
tags:
- Company
- Financial Services
- Fintech
- Consumer Finance
- Lending
- Cash Advance
- Personal Finance
- Mobile App
website: https://www.creditgenie.com/
---
