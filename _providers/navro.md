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
  url: https://navro.com/
- group: company
  title: ''
  type: About
  url: https://navro.com/about
- group: company
  title: ''
  type: Blog
  url: https://navro.com/knowledge-base
- group: operate
  title: ''
  type: Support
  url: https://navro.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://navro.com/regulations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navro.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navropayments/
- group: auth
  title: ''
  type: TrustCenter
  url: https://navro.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://navro.com/security
- group: auth
  href: https://artifacts.apis.io/navro/security/navro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/navro/llms/navro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navro-llms.txt
- group: agent
  href: https://artifacts.apis.io/navro/well-known/navro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navro-well-known.yml
- group: other
  href: https://artifacts.apis.io/navro/privacy/navro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/navro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/navro/compliance/navro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/navro-compliance.yml
created: '2026-07-17'
description: Navro (formerly Paytrix) is a London-based payments curation platform that lets large businesses move money globally through a single contract and API integration. Rather than stitching together a patchwork of banks and payment providers, Navro routes each payment via the right rail, currency and compliance model, executing millions of payouts across 140+ currencies and 200+ regions. Its products span Navro Workforce (global payroll, contractor and pension payouts), Navro Life (cross-border pensions), Navro Digital (payments for digital platforms and enterprises) and Navro Capital (international fund flows). Clients integrate once via the Navro API or use the no-code Navro Hub portal for real-time payment visibility and reporting. Founded by Aran Brown (CEO) and Eddie Harrison, Navro operates from London with offices in Ireland and the United States, and is authorised by the UK Financial Conduct Authority, the Central Bank of Ireland and FinCEN in the US.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navro.png
layout: provider
modified: '2026-07-20'
name: Navro
nav: Providers
network: true
overview: 'Navro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cross-Border Payments, and Payments Infrastructure.


  Navro''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navro/navro-2026-08-07T184734.png
security:
- kind: domain-security
  name: Navro Domain Security
  slug: navro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Navro Trust Center
  slug: navro-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: navro
tags:
- Company
- Fintech
- Payments
- Cross-Border Payments
- Payments Infrastructure
- Global Payroll
- Foreign Exchange
- Electronic Money
website: https://navro.com/
---
