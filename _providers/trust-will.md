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
  href: https://artifacts.apis.io/trust-will/security/trust-will-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trust-will-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trust-will/security/trust-will-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trust-will-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trust-will/security/trust-will-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trust-will-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustandwill.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/trust-will_stock/
- group: operate
  title: ''
  type: Support
  url: https://help.trustandwill.com/hc/en-us/
- group: company
  title: ''
  type: Blog
  url: https://trustandwill.com/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://trustandwill.com/compare
- group: start
  title: ''
  type: SignUp
  url: https://trustandwill.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.trustandwill.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustandwill.com/security/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustandwill.com/security/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://trustandwill.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://trustandwill.com/security
- group: design
  href: https://artifacts.apis.io/trust-will/conformance/trust-will-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trust-will-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trust-will/llms/trust-will-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trust-will-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trust-will/terms/trust-will-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trust-will-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trust-will/privacy/trust-will-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trust-will-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trust-will/compliance/trust-will-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trust-will-compliance.yml
- group: other
  href: https://artifacts.apis.io/trust-will/eligibility/trust-will-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trust-will-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trust-will/ai-preferences/trust-will-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trust-will-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trust-will/data-license/trust-will-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trust-will-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Trust & Will's own EstateOS launch announcement promises an "open API, MCP, and SDKs for enterprise integration" and api.trustandwill.com is a live first-party API host, but every documentation and discovery path on it 404s and the only route to it is the partnerships contact-sales form — there is no public developer portal, reference, or specification anywhere on the domain.
  evidence:
  - status: 200
    url: https://trustandwill.com/learn/estateos-launch-announcement
  - status: 404
    url: https://api.trustandwill.com/openapi.json
  - status: 404
    url: https://api.trustandwill.com/.well-known/oauth-authorization-server
  - status: 404
    url: https://trustandwill.com/llms.txt
  reason: sales-gate
  state: gated
created: '2026-08-05'
description: Trust & Will is a San Diego-based digital estate planning and probate company that lets individuals and families create legally valid wills, revocable living trusts, guardianship documents and probate filings online, with attorney-drafted state-specific documents and notarization support. Alongside its direct-to-consumer product it runs an enterprise and professional channel — EstateOS, plus programs for financial advisors, estate attorneys, nonprofits, banks and credit unions — that embeds estate planning into partner client experiences. The company reports more than one million members and 200+ enterprise partners including AARP, Fifth Third Bank, LPL Financial, UBS and USAA. Its EstateOS launch announcement states that an open API, MCP server and SDKs for enterprise integration are planned, but as of this profile no public developer portal, API reference or machine-readable specification is published — partner integration runs through a sales and partnership conversation.
image: https://trustandwill.com/images/trust-and-will-logo.png
layout: provider
modified: '2026-08-05'
name: Trust & Will
nav: Providers
network: true
overview: 'Trust & Will is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Estate Planning, Wills And Trusts, Probate, and Legal.


  Trust & Will''s developer surface includes support, engineering blog, pricing, signup flow, and 18 more developer resources.'
random_paper: 23
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 23.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trust-will/trust-will-2026-09-02T164415.png
security:
- kind: domain-security
  name: Trust & Will Domain Security
  slug: trust-will-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trust & Will Vulnerability Disclosure
  slug: trust-will-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Trust & Will Trust Center
  slug: trust-will-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: trust-will
tags:
- Company
- Estate Planning
- Wills And Trusts
- Probate
- Legal
- Financial Services
- Wealth Management
- Fintech
website: https://trustandwill.com/
---
