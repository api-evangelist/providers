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
  url: https://www.rogo.ai
- group: company
  title: ''
  type: Blog
  url: https://www.rogo.ai/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rogo-Technologies
- group: start
  title: ''
  type: SignUp
  url: https://tryrogo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rogo.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rogo.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rogo/security/rogo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rogo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rogo.ai
- group: design
  href: https://artifacts.apis.io/rogo/conformance/rogo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rogo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rogo/security/rogo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rogo-domain-security.yml
created: '2026-07-17'
description: Rogo is a New York-based artificial intelligence company building an AI platform purpose-built for the world's leading financial institutions. Founded by Gabriel Stengel, John Willett, and Tumas Rackaitis, Rogo serves 300+ institutions and 35,000+ bankers and investors with AI agents that execute end-to-end financial workflows — producing institutional-grade Excel models, investment memos, diligence materials, and slide decks. Its platform (including the Felix assistant) integrates with firm systems (SharePoint, CRM) and financial data providers (LSEG, FactSet, Capital IQ, PitchBook, Preqin, Dow Jones, SEC filings) and is custom-deployed with enterprise-grade, single-tenant security. Customers include Truist Securities, Nomura, and Baird. Rogo raised a $160M Series D led by Kleiner Perkins. Rogo publishes no public developer API, SDKs, or API documentation; this profile captures its identity and published security/compliance posture.
image: https://framerusercontent.com/images/Qm6IcYgHwjybaVJWGq8YTefXCE.jpg
layout: provider
modified: '2026-07-21'
name: Rogo
nav: Providers
network: true
overview: 'Rogo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Services, Investment Banking, and Fintech.


  Rogo''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 20.4
      score: 10.5
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rogo/rogo-2026-09-02T154051.png
security:
- kind: domain-security
  name: Rogo Domain Security
  slug: rogo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Rogo Trust Center
  slug: rogo-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 42001:2023, GDPR, CCPA, EU AI Act, VPAT
slug: rogo
tags:
- Company
- Artificial Intelligence
- Financial Services
- Investment Banking
- Fintech
- Enterprise AI
- AI Agents
- Private Equity
website: https://www.rogo.ai
---
