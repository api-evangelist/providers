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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tranched/security/tranched-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tranched-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tranched.fi/
- group: company
  title: ''
  type: Blog
  url: https://tranched.fi/blog
- group: operate
  title: ''
  type: Support
  url: https://tranched.fi/speaktotheteam
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tranched.fi/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tranched.fi/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://tranched.fi/security
- group: auth
  title: ''
  type: Security
  url: https://tranched.fi/security
- group: auth
  href: https://artifacts.apis.io/tranched/security/tranched-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tranched-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tranched/security/tranched-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tranched-trust-center.yml
- group: design
  href: https://artifacts.apis.io/tranched/conformance/tranched-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tranched-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tranched/well-known/tranched-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tranched-well-known.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/tranched
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TranchedFi
- group: other
  href: https://artifacts.apis.io/tranched/privacy/tranched-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tranched-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tranched/compliance/tranched-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tranched-compliance.yml
created: '2026-07-17'
description: Tranched is a London-based fintech building an embedded, on-chain securitisation platform that connects fintech lenders and loan originators directly to professional investors. Its "Deep Tokenisation" approach represents loans as on-chain tokens governed by Smart Loan Agreements and automated waterfall contracts, letting originators structure and launch institutional-grade asset-based financing transactions up to 90% faster and at lower cost than traditional securitisation, with automated compliance, reporting, and monitoring. Tranched connects to a lender's loan management system via API integration to retrieve the data required for assigning and monitoring loans. Founded in 2023 by Clement Larrue and Michael Elalouf, the company raised a $3.4M pre-seed round led by Speedinvest in November 2024.
image: https://framerusercontent.com/images/8ejuTK9z24sDXLuwNyJmx0I6E.png
layout: provider
modified: '2026-07-21'
name: Tranched
nav: Providers
network: true
overview: 'Tranched is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Securitization, and Asset-Based Finance.


  Tranched''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tranched/tranched-2026-09-02T164114.png
security:
- kind: domain-security
  name: Tranched Domain Security
  slug: tranched-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Tranched Vulnerability Disclosure
  slug: tranched-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Tranched Trust Center
  slug: tranched-trust-center
  summary_line: GDPR, SOC 2 Type II, ISO/IEC 27001, ISO 22301
slug: tranched
tags:
- Company
- Financial Services
- Fintech
- Securitization
- Asset-Based Finance
- Tokenization
- Blockchain
- Private Credit
- Capital Markets
- Lending
website: https://tranched.fi/
---
