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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kodo/llms/kodo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kodo-llms.txt
- group: other
  href: https://artifacts.apis.io/kodo/hosts/kodo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kodo-hosts.yml
- group: other
  href: https://artifacts.apis.io/kodo/vendors/kodo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kodo-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.kodo.co/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kodo.co/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.kodo.co/security
- group: start
  title: ''
  type: Sandbox
  url: https://dash.kodo.co/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kodo.co/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://dash.kodo.co/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kodo.co/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.kodo.co/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kodo.co/
- group: auth
  href: https://artifacts.apis.io/kodo/security/kodo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kodo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kodo/security/kodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kodo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kodo.co/
- group: commercial
  href: https://artifacts.apis.io/kodo/terms/kodo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kodo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kodo/privacy/kodo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kodo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kodo/eligibility/kodo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kodo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kodo/ai-preferences/kodo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kodo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kodo/data-license/kodo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kodo-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://sandbox.dash.kodo.co/mcp
  - status: 200
    url: https://www.kodo.co/
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Kodo is a Customer Delight Platform that helps businesses engage with their customers through personalized experiences, feedback collection, and loyalty programs. The company provides a suite of APIs enabling integration of its services into existing applications, allowing developers to retrieve customer insights, manage campaigns, and automate interactions. Founded with a focus on delighting end‑users, Kodo aims to empower brands to build stronger relationships and drive growth through data‑driven engagement tools.
image: https://www.kodo.co/marketing/source/assets/seo/kodo-social.png
layout: provider
modified: '2026-10-24'
name: Kodo
nav: Providers
network: true
overview: 'Kodo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Intelligence, Loyalty, Rewards, Ad Network, and Surveys.


  Kodo''s developer surface includes sandbox, getting-started guide, engineering blog, documentation, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.31
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kodo/kodo-2026-11-03T134459.png
security:
- kind: domain-security
  name: Kodo Domain Security
  slug: kodo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kodo Vulnerability Disclosure
  slug: kodo-vulnerability-disclosure
  summary_line: no policy recorded
slug: kodo
tags:
- Customer Intelligence
- Loyalty
- Rewards
- Ad Network
- Surveys
- Customer Data Platform
website: https://www.kodo.co/
---
