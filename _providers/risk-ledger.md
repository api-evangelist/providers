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
  href: https://artifacts.apis.io/risk-ledger/security/risk-ledger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/risk-ledger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riskledger.com
- group: docs
  title: ''
  type: Documentation
  url: https://riskledger.com/help
- group: operate
  title: ''
  type: Support
  url: https://riskledger.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://riskledger.com/help
- group: company
  title: ''
  type: Blog
  url: https://riskledger.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riskledger
- group: operate
  title: ''
  type: ChangeLog
  url: https://riskledger.com/changelog
- group: operate
  href: https://artifacts.apis.io/risk-ledger/changelog/risk-ledger-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/risk-ledger-changelog.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://riskledger.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.riskledger.com/auth/login
- group: start
  title: ''
  type: SignUp
  url: https://riskledger.com/book-a-demo
- group: auth
  title: ''
  type: Security
  url: https://riskledger.com/responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/risk-ledger/security/risk-ledger-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/risk-ledger-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/risk-ledger/security/risk-ledger-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/risk-ledger-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://riskledger.com/security-profile
- group: other
  href: https://artifacts.apis.io/risk-ledger/privacy/risk-ledger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/risk-ledger-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/risk-ledger/compliance/risk-ledger-compliance.yml
  title: ''
  type: Attestations
  url: compliance/risk-ledger-compliance.yml
created: '2026-07-17'
description: Risk Ledger is a London-based third-party and supply chain risk management platform that helps organizations assess, monitor, and continuously manage the security risks across their supplier networks. Through its "Active Supply Chain Security" model and a connected network of 16,000+ organizations, suppliers complete a single standardized security assessment once and share it with every client, eliminating repetitive questionnaires. The platform maps supply chains from third through sixth parties, surfaces concentration risk, and delivers emerging-threat intelligence and breach monitoring with remediation tracking. Risk Ledger serves the public sector, critical national infrastructure, financial services and insurance, and technology sectors, and is ISO/IEC 27001 and Cyber Essentials certified. It is backed by Seedcamp.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/risk-ledger.png
layout: provider
modified: '2026-07-21'
name: Risk Ledger
nav: Providers
network: true
overview: 'Risk Ledger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Third-Party Risk Management, and Supply Chain Security.


  Risk Ledger''s developer surface includes documentation, support, engineering blog, changelog, signup flow, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/risk-ledger/risk-ledger-2026-10-11T192505.png
security:
- kind: domain-security
  name: Risk Ledger Domain Security
  slug: risk-ledger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Risk Ledger Vulnerability Disclosure
  slug: risk-ledger-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Risk Ledger Trust Center
  slug: risk-ledger-trust-center
  summary_line: ISO/IEC 27001, Cyber Essentials
slug: risk-ledger
tags:
- Company
- Security
- Cybersecurity
- Third-Party Risk Management
- Supply Chain Security
- Risk Management
- Compliance
- Governance
- Software-as-a-Service
website: https://riskledger.com
---
