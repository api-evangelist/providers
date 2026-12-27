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
- description: API documentation for iVerify services.
  name: iVerify API
  slug: iverify-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/iverify/well-known/iverify-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iverify-www-security.txt
- group: auth
  title: ''
  type: Security
  url: https://iverify.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/iverify/conformance/iverify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iverify-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iverify/llms/iverify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iverify-llms.txt
- group: auth
  href: https://artifacts.apis.io/iverify/well-known/iverify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/iverify-security.txt
- group: agent
  href: https://artifacts.apis.io/iverify/well-known/iverify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iverify-well-known.yml
- group: other
  href: https://artifacts.apis.io/iverify/hosts/iverify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iverify-hosts.yml
- group: other
  href: https://artifacts.apis.io/iverify/vendors/iverify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iverify-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.iverify.com/team
- group: auth
  href: https://artifacts.apis.io/iverify/security/iverify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iverify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iverify/security/iverify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iverify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iverify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.iverify.io/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.iverify.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iverify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.iverify.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iverify.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iverify.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.iverify.com/contact-us
coverage:
  checked: '2026-12-04'
  detail: Documentation is hosted on Gitbook and renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://documentation.iverify.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: iVerify provides mobile endpoint detection and response (EDR) and threat hunting solutions for iOS and Android devices. Their platform collects kernel‑adjacent telemetry, applies behavioral baselining and AI‑driven analytics to protect enterprises, MSPs, and high‑risk users. iVerify offers products such as Enterprise Mobile EDR, SmishGuard, and Threat Intelligence, with pricing per device and customizable coverage. The company emphasizes privacy, compliance, and integration with security operations centers, serving customers worldwide.
image: https://framerusercontent.com/assets/UQgPDfKuIVm2odPojMrESEKNNJc.png
layout: provider
modified: '2026-12-04'
name: iVerify
nav: Providers
network: true
overview: 'iVerify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile Security, Endpoint Detection and Response, Threat Hunting, iOS, and Android.


  iVerify''s developer surface includes documentation, API reference, pricing, engineering blog, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 19.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: iVerify Domain Security
  slug: iverify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: iVerify Vulnerability Disclosure
  slug: iverify-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iverify
tags:
- Mobile Security
- Endpoint Detection and Response
- Threat Hunting
- iOS
- Android
- Enterprise
website: https://www.iverify.com/
---
