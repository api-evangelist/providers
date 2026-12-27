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
- group: auth
  title: ''
  type: Security
  url: https://postboxservices.com/security-policy
- group: agent
  href: https://artifacts.apis.io/postboxservices-com/llms/postboxservices-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postboxservices-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-security-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-redirect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-redirect-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-mx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-mx-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-mailtester-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-mailtester-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-dmarc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-dmarc-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-bl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-bl-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-aprf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-aprf-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postboxservices-com-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/postboxservices-com/well-known/postboxservices-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postboxservices-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postboxservices-com/hosts/postboxservices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postboxservices-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/postboxservices-com/vendors/postboxservices-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postboxservices-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postboxservices.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postboxservices.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://app.postboxservices.com/login
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/security/postboxservices-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postboxservices-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postboxservices-com/security/postboxservices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postboxservices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postboxservices.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://postboxservices.com/mcp
  - status: 200
    url: https://postboxservices.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: Postbox Services provides email deliverability and email security consulting, offering AI‑powered tools, audits, and ongoing management to help businesses ensure their messages reach inboxes safely. Services include deliverability audits, BIMI implementation, anti‑spoofing, DMARC monitoring, and custom email infrastructure management, serving over 500 clients and handling more than 100 million emails.
image: https://postboxservices.com/assets/og-default.png
layout: provider
modified: '2026-11-21'
name: Postbox Services
nav: Providers
network: true
overview: Postbox Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Deliverability, Security, Consulting, and Artificial Intelligence.
random_paper: 15
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 13.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postbox Services Domain Security
  slug: postboxservices-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Postbox Services Vulnerability Disclosure
  slug: postboxservices-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postboxservices-com
tags:
- Email
- Deliverability
- Security
- Consulting
- Artificial Intelligence
- Company
website: https://postboxservices.com/
---
