---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/qlikview-com/plans/qlikview-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlikview-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/qlikview-com/authentication/qlikview-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qlikview-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/qlikview-com/llms/qlikview-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qlikview-com-llms.txt
- group: other
  href: https://artifacts.apis.io/qlikview-com/hosts/qlikview-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qlikview-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qlikview-com/vendors/qlikview-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qlikview-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/qlikview-com/packages/qlikview-com-packages.yml
  title: ''
  type: SDKs
  url: packages/qlikview-com-packages.yml
- group: build
  href: https://artifacts.apis.io/qlikview-com/packages/qlikview-com-packages.yml
  title: ''
  type: Packages
  url: packages/qlikview-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.qlik.com/us/company/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qlik.com/us/legal/terms-of-use
- group: operate
  title: ''
  type: Roadmap
  url: https://www.qlik.com/us/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qlik.com/us/company/trust/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qlik.com/us/di/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.qlik.com/us/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.qlik.com/us/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.qlik.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.qlik.com/en-US/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.qlik.com/
- group: auth
  href: https://artifacts.apis.io/qlikview-com/security/qlikview-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlikview-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.qlikview.com
- group: commercial
  href: https://artifacts.apis.io/qlikview-com/terms/qlikview-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qlikview-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qlikview-com/privacy/qlikview-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qlikview-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qlikview-com/compliance/qlikview-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qlikview-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/qlikview-com/eligibility/qlikview-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qlikview-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qlikview-com/ai-preferences/qlikview-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qlikview-com-ai-preferences.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.qlikview.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Qlik provides analytics and data integration solutions that enable enterprises to turn data into trusted, AI‑ready insights. Its portfolio includes Qlik Cloud Analytics (SaaS) and Qlik Sense (on‑premises) for data visualization, real‑time data movement, and AI‑driven analytics. The company serves organizations across industries such as financial services, government, healthcare, and manufacturing.
image: https://www.qlik.com/qlik-og-default.png
layout: provider
modified: '2026-10-25'
name: Qlik
nav: Providers
network: true
overview: 'Qlik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Business Intelligence, Data Integration, Cloud Analytics, and Enterprise Software.


  Qlik''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Qlik Plans Pricing
  plan_count: 4
  slug: qlikview-com-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qlikview-com/qlikview-com-2026-11-03T141752.png
security:
- kind: authentication
  name: Qlik Authentication
  slug: qlikview-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Qlik Domain Security
  slug: qlikview-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qlikview-com
tags:
- Analytics
- Business Intelligence
- Data Integration
- Cloud Analytics
- Enterprise Software
website: http://www.qlikview.com
---
