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
  url: https://www.payitgov.com/
- group: company
  title: ''
  type: Blog
  url: https://payitgov.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://payitgov.com/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://payitgov.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://payitgov.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payitgov.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payitgov.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/payit/conformance/payit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payit-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://payitgov.com/security-and-compliance/
- group: auth
  href: https://artifacts.apis.io/payit/security/payit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/payit/security/payit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/payit/llms/payit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payit-llms.txt
- group: commercial
  href: https://artifacts.apis.io/payit/terms/payit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payit/privacy/payit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payit/compliance/payit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payit-compliance.yml
- group: other
  href: https://artifacts.apis.io/payit/eligibility/payit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/payit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/payit/ai-preferences/payit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/payit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/payit/data-license/payit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/payit-data-license.yml
created: '2026-07-17'
description: PayIt is a customer experience and payments platform for state and local government, founded in 2013 and headquartered in Kansas City, Missouri. Through a unified resident profile that works across departments and jurisdictions, PayIt lets agencies digitize transactions, reduce manual work, and accelerate revenue collection. Its solutions span property tax, courts/tickets and fines, utilities, licensing and permitting, driver and vehicle services, identity and insurance verification, outdoor recreation licensing, and tolling, backed by AI-powered features (Smart Works, Smart Reconcile, Agent Assistant, Smart Guide). The platform serves over 150 million residents across North America and is backed by Insight Partners. PayIt does not publish a public developer API or documentation surface.
image: https://payitgov.com/wp-content/uploads/2023/10/PayIt.png
layout: provider
modified: '2026-07-20'
name: PayIt
nav: Providers
network: true
overview: 'PayIt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, GovTech, Payments, and Digital Government.


  PayIt''s developer surface includes engineering blog, support, pricing, signup flow, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 13.3
      score: 21.1
      weight: 0.15
    base: 22.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.91
  coverage:
    artifact_dirs: 14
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/payit/payit-2026-08-07T191636.png
security:
- kind: domain-security
  name: PayIt Domain Security
  slug: payit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PayIt Trust Center
  slug: payit-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO 27001, ISO 27018, PCI DSS Level 1, NIST 800-Series
slug: payit
tags:
- Company
- Government
- GovTech
- Payments
- Digital Government
- Public Sector
- Citizen Experience
- DMV
website: https://www.payitgov.com/
---
