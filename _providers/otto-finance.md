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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://ottofinance.io/security
- group: agent
  href: https://artifacts.apis.io/otto-finance/well-known/otto-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/otto-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/otto-finance/hosts/otto-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/otto-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/otto-finance/vendors/otto-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/otto-finance-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ottofinance.io/security
- group: auth
  href: https://artifacts.apis.io/otto-finance/security/otto-finance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/otto-finance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/otto-finance/security/otto-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/otto-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ottofinance.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ottofinance.io/platform
- group: docs
  title: ''
  type: APIReference
  url: https://ottofinance.io/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://ottofinance.io/platform
- group: operate
  title: ''
  type: Support
  url: https://ottofinance.io/contact
- group: company
  title: ''
  type: Blog
  url: https://ottofinance.io/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ottofinance.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ottofinance.io/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/otto-finance/terms/otto-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/otto-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/otto-finance/privacy/otto-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/otto-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/otto-finance/compliance/otto-finance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/otto-finance-compliance.yml
- group: other
  href: https://artifacts.apis.io/otto-finance/eligibility/otto-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/otto-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/otto-finance/ai-preferences/otto-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/otto-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/otto-finance/data-license/otto-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/otto-finance-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: No developer documentation or API specifications were found on ottofinance.io domains.
  evidence:
  - status: 200
    url: https://ottofinance.io/platform
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: Otto Finance provides an AI‑driven automation and governance platform for regulated UK wealth management firms. It streamlines onboarding, annual reviews, compliance and client workflow automation, delivering a full audit trail and real‑time monitoring. The solution connects to existing systems, automates critical processes, and ensures security and data protection compliance, serving firms with billions in assets under management.
image: https://ottofinance.io/og-image.png
layout: provider
modified: '2026-10-23'
name: Otto Finance
nav: Providers
network: true
overview: 'Otto Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Automation, and Artificial Intelligence.


  Otto Finance''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.04
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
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
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/otto-finance/otto-finance-2026-11-03T140755.png
security:
- kind: domain-security
  name: Otto Finance Domain Security
  slug: otto-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Otto Finance Trust Center
  slug: otto-finance-trust-center
  summary_line: ISO 27001, GDPR
slug: otto-finance
tags:
- Company
- Fintech
- Wealth Management
- Automation
- Artificial Intelligence
website: https://www.ottofinance.io/
---
