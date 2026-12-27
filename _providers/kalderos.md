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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: Model N
  type: ParentCompany
  url: https://apis.io/providers/model-n/
- group: auth
  href: https://artifacts.apis.io/kalderos/security/kalderos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kalderos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kalderos.com/
- group: company
  title: ''
  type: About
  url: https://www.kalderos.com/company/about
- group: operate
  title: ''
  type: Support
  url: https://help.kalderos.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.kalderos.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.kalderos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kalderos.com/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kalderos.com/company/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kalderos.com/company/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.kalderos.com/company/security
- group: auth
  href: https://artifacts.apis.io/kalderos/security/kalderos-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kalderos-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kalderos.com/company/security
- group: auth
  href: https://artifacts.apis.io/kalderos/security/kalderos-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kalderos-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kalderos/conformance/kalderos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kalderos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kalderos/llms/kalderos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kalderos-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kalderos/terms/kalderos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kalderos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kalderos/privacy/kalderos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kalderos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kalderos/compliance/kalderos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/kalderos-compliance.yml
- group: other
  href: https://artifacts.apis.io/kalderos/eligibility/kalderos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kalderos-eligibility.yml
created: '2026-07-17'
description: Kalderos is a Chicago-based healthcare technology company, founded in 2016, that built what it calls the first Drug Discount Management platform. It helps pharmaceutical manufacturers, covered entities (safety-net healthcare providers), and state Medicaid programs manage compliance across U.S. drug discount programs — most notably 340B — using data, AI, and machine learning to identify noncompliant or duplicate discounts, streamline good-faith-inquiry and dispute resolution, and move rebates transparently between stakeholders. Marquee products include 340B Pay, the Truzo rebate-payment platform, Discount Hub for covered entities, and MDRP and Commercial Discount Monitoring for manufacturers. Kalderos was acquired by Model N in 2024 to expand Model N's revenue-management and 340B capabilities for life sciences. This profile was surfaced as a portfolio company of Bain Capital Ventures and enriched by the API Evangelist pipeline; Kalderos operates a customer-facing application
  (app.kalderos.com) and previously published developer API documentation that is no longer resolvable post-acquisition.
image: https://cdn.prod.website-files.com/5e879131f99d7c509b67cd6f/61d62544bcc700e78a7e1cb1_Kalderos_Open_Graph.png
layout: provider
modified: '2026-07-19'
name: Kalderos
nav: Providers
network: true
overview: 'Kalderos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, 340B, Drug Discounts, and Rebate Management.


  Kalderos'' developer surface includes support, engineering blog, and 18 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 15.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kalderos/kalderos-2026-07-25T223429.png
security:
- kind: domain-security
  name: Kalderos Domain Security
  slug: kalderos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kalderos Vulnerability Disclosure
  slug: kalderos-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Kalderos Trust Center
  slug: kalderos-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO 27001, NIST SP 800-53, HIPAA
slug: kalderos
tags:
- Company
- Healthcare
- 340B
- Drug Discounts
- Rebate Management
- Compliance
- Life Sciences
- Pharmaceuticals
- Medicaid
- Health Tech
website: https://www.kalderos.com/
---
