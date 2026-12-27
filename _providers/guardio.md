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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guardio provides an API for its security platform, documented on the Guardio developer portal.
  name: Guardio API
  slug: guardio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/guardio/plans/guardio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guardio-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/guardio/llms/guardio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guardio-llms.txt
- group: agent
  href: https://artifacts.apis.io/guardio/well-known/guardio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guardio-well-known.yml
- group: other
  href: https://artifacts.apis.io/guardio/hosts/guardio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guardio-hosts.yml
- group: other
  href: https://artifacts.apis.io/guardio/vendors/guardio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guardio-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://guard.io/login
- group: other
  title: ''
  type: Leadership
  url: https://guard.io/team
- group: docs
  title: ''
  type: Documentation
  url: https://help.guard.io/
- group: auth
  href: https://artifacts.apis.io/guardio/security/guardio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guard.io
- group: docs
  title: ''
  type: APIReference
  url: https://guard.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://guard.io/get-started
- group: operate
  title: ''
  type: Support
  url: https://help.guard.io/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://guard.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://guard.io/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guard.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guard.io/privacy-policy
coverage:
  checked: '2026-12-03'
  detail: The Guardio developer portal renders its API reference with JavaScript, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://guard.io/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Guardio provides powerful online protection for individuals and businesses, securing digital lives against scams, phishing, malware, and other cyber threats. Their platform offers real‑time threat detection, blocking of malicious websites, and comprehensive security insights across devices and accounts, helping users stay safe in an increasingly hostile internet environment.
image: https://cdn.prod.website-files.com/660aad6ed4b43a5ebeb55a52/688a39fa7b181c4af37e7505_og.png
layout: provider
modified: '2026-12-02'
name: Guardio
nav: Providers
network: true
overview: 'Guardio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Cybersecurity, Protection, Consumer, and Software-as-a-Service.


  Guardio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Guardio Plans Pricing
  plan_count: 19
  slug: guardio-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guardio/guardio-2026-12-08T213531.png
security:
- kind: domain-security
  name: Guardio Domain Security
  slug: guardio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guardio
tags:
- Security
- Cybersecurity
- Protection
- Consumer
- Software-as-a-Service
website: https://guard.io
---
