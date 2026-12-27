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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/zerofox/llms/zerofox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerofox-llms.txt
- group: agent
  href: https://artifacts.apis.io/zerofox/well-known/zerofox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerofox-well-known.yml
- group: other
  href: https://artifacts.apis.io/zerofox/hosts/zerofox-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zerofox-hosts.yml
- group: other
  href: https://artifacts.apis.io/zerofox/vendors/zerofox-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zerofox-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zerofox.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zerofox.com/terms-and-transparency/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zerofox.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zerofox.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zerofox.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://cloud.zerofox.com/login/?next=/sso/zendesk/authorize/%3Fbrand_id%3D830498%26locale_id%3D1%26return_to%3Dhttps%253A%252F%252Fsupport.zerofox.com%252Fhc%26timestamp%3D1798207438
- group: docs
  title: ''
  type: Documentation
  url: https://www.zerofox.com/guides/esg-easm-report/
- group: company
  title: ''
  type: Blog
  url: https://www.zerofox.com/blog/
- group: auth
  href: https://artifacts.apis.io/zerofox/security/zerofox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerofox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zerofox.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://ask.zerofox.com/mcp
  - status: 200
    url: https://www.zerofox.com/
  - status: null
    url: https://forgeglobal.com/zerofox_stock/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: ZeroFox is a cybersecurity company that provides an AI‑driven platform to protect organizations from digital threats across social media, web, and other external attack surfaces. Their solutions include threat intelligence, brand protection, attack surface monitoring, and automated response capabilities, helping customers detect, investigate, and remediate malicious activity in real time. ZeroFox serves enterprises worldwide, offering integrations, APIs, and a developer portal for security operations and threat intelligence workflows.
layout: provider
modified: '2026-12-25'
name: ZeroFox
nav: Providers
network: true
overview: 'ZeroFox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Threat Intelligence, Brand Protection, Executive Protection, Physical Security Intelligence, and Threat Detection.


  ZeroFox''s developer surface includes pricing, documentation, engineering blog, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZeroFox Domain Security
  slug: zerofox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zerofox
tags:
- Threat Intelligence
- Brand Protection
- Executive Protection
- Physical Security Intelligence
- Threat Detection
- Incident Response
- Enterprise Security
website: https://www.zerofox.com/
---
