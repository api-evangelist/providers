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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ylookup.ai
- group: auth
  title: ''
  type: Security
  url: https://www.ylookup.ai/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ylookup.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.ylookup.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ylookup.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ylookup.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.ylookup.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ylookup
- group: auth
  href: https://artifacts.apis.io/ylookup/security/ylookup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ylookup-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ylookup/conformance/ylookup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ylookup-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/ylookup/terms/ylookup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ylookup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ylookup/privacy/ylookup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ylookup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ylookup/compliance/ylookup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ylookup-compliance.yml
- group: other
  href: https://artifacts.apis.io/ylookup/eligibility/ylookup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ylookup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ylookup/ai-preferences/ylookup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ylookup-ai-preferences.yml
created: '2026-07-17'
description: Ylookup is a London-based fintech (founded 2025, EQT Ventures-backed) building an agentic workflow engine for fund administration, corporate services, tax, audit, and deal advisory firms. Its platform embeds trusted AI agents into existing tools (Excel, PDFs, Investran, Paxus) as a centralized processing layer — no data migration required — with specialized agents for extracting data from financial documents (LPAs, debt agreements, KYC/AML and tax forms), real-time reconciliation across spreadsheets and sources, financial analysis, and four-eye review. The company reports an average 76% time saved across live processes such as fund-accounting migration, client onboarding, financial-statement preparation, and K-1 data extraction. Ylookup publishes no public developer API, documentation, or SDKs at this time; this profile captures its identity and published security/compliance posture.
image: https://framerusercontent.com/assets/qClolBnF5Ha6vdA2x8MJJed8c.png
layout: provider
modified: '2026-07-21'
name: Ylookup
nav: Providers
network: true
overview: 'Ylookup is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, AI Agents, and Fund Administration.


  Ylookup''s developer surface includes support and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 18.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
  previous_composite: 19.7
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
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ylookup/ylookup-2026-09-02T171300.png
security:
- kind: domain-security
  name: Ylookup Domain Security
  slug: ylookup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ylookup Trust Center
  slug: ylookup-trust-center
  summary_line: SOC 2 Type 1, ISO 27001, GDPR
slug: ylookup
tags:
- Company
- Fintech
- Artificial Intelligence
- AI Agents
- Fund Administration
- Corporate Services
- Financial Services
- Workflow Automation
- Tax and Audit
website: https://www.ylookup.ai
---
