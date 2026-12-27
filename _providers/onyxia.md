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
api_count: 1
apis:
- description: Onyxia provides a security readiness platform with AI-driven cyber governance and risk compliance.
  name: Onyxia API
  slug: onyxia-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/onyxia/conformance/onyxia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onyxia-conformance.yml
- group: other
  href: https://artifacts.apis.io/onyxia/hosts/onyxia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onyxia-hosts.yml
- group: other
  href: https://artifacts.apis.io/onyxia/vendors/onyxia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onyxia-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.onyxia.io/support
- group: company
  title: ''
  type: Newsroom
  url: https://www.onyxia.io/newsroom
- group: auth
  href: https://artifacts.apis.io/onyxia/security/onyxia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onyxia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onyxia.io/
- group: company
  title: ''
  type: AboutUs
  url: https://www.onyxia.io/about-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onyxia.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.onyxia.io/terms-of-use
- group: operate
  title: ''
  type: ContactUs
  url: https://www.onyxia.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.onyxia.io/blog
coverage:
  checked: '2026-12-17'
  detail: Documentation is rendered via JavaScript and provides no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://www.onyxia.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Onyxia provides a security readiness platform that leverages AI to deliver agentic cyber governance, threat exposure management, and risk compliance across industries such as healthcare, critical infrastructure, and retail. The platform offers tools for continuous monitoring, data‑driven program governance, and automated decision support to help security teams reduce overload and improve resilience.
image: http://static1.squarespace.com/static/68ed195764f21478974d4565/t/690cd53e14bb8260e5110ee4/1719967086808/16_9+%28a%29+%281%29.png?format=1500w
layout: provider
modified: '2026-12-17'
name: Onyxia
nav: Providers
network: true
overview: 'Onyxia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, Cybersecurity, and Platform.


  Onyxia''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onyxia Domain Security
  slug: onyxia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onyxia
tags:
- Company
- Security
- Artificial Intelligence
- Cybersecurity
- Platform
website: https://www.onyxia.io/
---
