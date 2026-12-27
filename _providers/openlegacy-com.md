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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/openlegacy-com/well-known/openlegacy-com-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openlegacy-com-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/openlegacy-com/well-known/openlegacy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openlegacy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openlegacy-com/hosts/openlegacy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlegacy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openlegacy-com/vendors/openlegacy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openlegacy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openlegacy.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.openlegacy.com/company/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openlegacy.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openlegacy.com/blog/plans-to-support-legacy-systems
- group: company
  title: ''
  type: Newsroom
  url: https://www.openlegacy.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.openlegacy.com/ja/company/management
- group: company
  title: ''
  type: Blog
  url: https://www.openlegacy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openlegacy
- group: auth
  href: https://artifacts.apis.io/openlegacy-com/security/openlegacy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlegacy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openlegacy.com/
- group: commercial
  href: https://artifacts.apis.io/openlegacy-com/terms/openlegacy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openlegacy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openlegacy-com/privacy/openlegacy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openlegacy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openlegacy-com/eligibility/openlegacy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openlegacy-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openlegacy-com/ai-preferences/openlegacy-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openlegacy-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openlegacy-com/data-license/openlegacy-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openlegacy-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://openlegacy.com/mcp
  - status: 200
    url: https://openlegacy.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: OpenLegacy provides an AI‑driven legacy modernization platform that enables enterprises to modernize, expose, and integrate legacy systems without rewriting code. Using low‑code tools, automated API generation, and cloud‑ready deployment, OpenLegacy helps organizations create secure, scalable APIs over mainframes, COBOL, and other legacy applications, accelerating digital transformation while preserving existing investments.
layout: provider
modified: '2026-10-21'
name: OpenLegacy
nav: Providers
network: true
overview: 'OpenLegacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legacy Modernization, API Generation, Low-Code, and Cloud Integration.


  OpenLegacy''s developer surface includes support, pricing, engineering blog, and 16 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openlegacy-com/openlegacy-com-2026-11-03T140646.png
security:
- kind: domain-security
  name: OpenLegacy Domain Security
  slug: openlegacy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openlegacy-com
tags:
- Company
- Legacy Modernization
- API Generation
- Low-Code
- Cloud Integration
website: https://openlegacy.com/
---
