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
  url: https://www.hanoverpark.com
- group: start
  title: ''
  type: Login
  url: https://app.hanoverpark.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.hanoverpark.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hanoverpark.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hanoverpark.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hanoverpark.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.hanoverpark.com/security
- group: auth
  href: https://artifacts.apis.io/hanover-park/security/hanover-park-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hanover-park-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hanover-park/security/hanover-park-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hanover-park-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/hanover-park/terms/hanover-park-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hanover-park-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hanover-park/privacy/hanover-park-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hanover-park-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hanover-park/compliance/hanover-park-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hanover-park-compliance.yml
- group: other
  href: https://artifacts.apis.io/hanover-park/eligibility/hanover-park-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hanover-park-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hanover-park/ai-preferences/hanover-park-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hanover-park-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hanover-park/data-license/hanover-park-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hanover-park-data-license.yml
created: '2026-07-17'
description: Hanover Park is an AI-native ERP and fund administration platform for private market investors, unifying fund accounting, portfolio intelligence, and the LP experience in a single system of record. It pairs a proprietary general ledger, waterfall engine, investor portal, and portfolio management layer with AI agents that read email, propose journal entries, and extract portfolio updates, all reviewed by expert fund accountants. The platform automates capital calls, cash reconciliation, general-ledger posting, KPI collection, and reporting for venture capital, private equity, and other private-market firms. Founded in 2024 and headquartered around a modern back-office thesis, Hanover Park raised a $27M Series A led by Emergence Capital (with Lux Capital and Susa Ventures) and has grown from $1B to $15B in assets under administration. The company is SOC 1 Type II and SOC 2 Type II certified with a zero-trust, client-isolated AI architecture. No public API or developer program
  is published at this time; the product is delivered as a login-gated SaaS application.
image: https://framerusercontent.com/images/1TZT96wosKi4ajg2rf9ZSAM8K74.png
layout: provider
modified: '2026-07-19'
name: Hanover Park
nav: Providers
network: true
overview: 'Hanover Park is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Fund Administration, Private Equity, and Venture Capital.


  Hanover Park''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hanover-park/hanover-park-2026-07-25T220631.png
security:
- kind: domain-security
  name: Hanover Park Domain Security
  slug: hanover-park-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Hanover Park Trust Center
  slug: hanover-park-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II
slug: hanover-park
tags:
- Company
- Enterprise Software
- Fund Administration
- Private Equity
- Venture Capital
- Fintech
- Financial Operations
- Artificial Intelligence
- ERP
- Back Office
website: https://www.hanoverpark.com
---
