---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: CookieScript provides a cookie consent management API documented at https://cookie-script.com/documentation/.
  name: CookieScript API
  slug: cookiescript-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cookie-script.com/legal/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/cookie-script/plans/cookie-script-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cookie-script-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cookie-script/changelog/cookie-script-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cookie-script-changelog.yml
- group: design
  href: https://artifacts.apis.io/cookie-script/conformance/cookie-script-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cookie-script-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cookie-script/llms/cookie-script-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cookie-script-llms.txt
- group: other
  href: https://artifacts.apis.io/cookie-script/hosts/cookie-script-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cookie-script-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cookie-script.com
- group: company
  title: ''
  type: Newsroom
  url: https://cookie-script.com/news/
- group: start
  title: ''
  type: Login
  url: https://cookie-script.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.cookie-script.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cookie-script.com/en/collections/7262-getting-started
- group: auth
  href: https://artifacts.apis.io/cookie-script/security/cookie-script-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cookie-script-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cookie-script.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cookie-script.com/documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://cookie-script.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://cookie-script.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.cookie-script.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.cookie-script.com/en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cookie-script.com/privacy-policy-generator
coverage:
  checked: '2026-11-16'
  detail: Documentation is provided as HTML pages without a machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://cookie-script.com/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: CookieScript provides a comprehensive cookie consent management platform that helps websites comply with global privacy regulations such as GDPR, CCPA, ePR, and LGPD. It offers customizable consent banners, multilingual support, detailed consent statistics, and integration with major e‑commerce platforms like WordPress, Shopify, and Wix. The solution includes tools for automatic cookie scanning, consent mode, and a privacy‑policy generator, aiming to make compliance affordable and easy for businesses of all sizes.
image: https://cookie-script.com/images/share/image4-600.png
layout: provider
modified: '2026-11-16'
name: CookieScript
nav: Providers
network: true
overview: 'CookieScript is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cookie Consent, GDPR Compliance, Privacy Management, Consent Management Platform, and Website Compliance.


  CookieScript''s developer surface includes changelog, getting-started guide, documentation, pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: CookieScript Plans Pricing
  plan_count: 4
  slug: cookie-script-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CookieScript Domain Security
  slug: cookie-script-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cookie-script
tags:
- Cookie Consent
- GDPR Compliance
- Privacy Management
- Consent Management Platform
- Website Compliance
- Data Protection
website: https://cookie-script.com/
---
