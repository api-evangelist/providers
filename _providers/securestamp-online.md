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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/securestamp-online/plans/securestamp-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/securestamp-online-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://securestamp.online/es/privacy
- group: agent
  href: https://artifacts.apis.io/securestamp-online/llms/securestamp-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securestamp-online-llms.txt
- group: auth
  href: https://artifacts.apis.io/securestamp-online/well-known/securestamp-online-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/securestamp-online-security.txt
- group: agent
  href: https://artifacts.apis.io/securestamp-online/well-known/securestamp-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securestamp-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/securestamp-online/hosts/securestamp-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/securestamp-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/securestamp-online/vendors/securestamp-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/securestamp-online-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securestamp.online/es/terms
- group: operate
  title: ''
  type: Support
  url: https://securestamp.online/es/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securestamp.online/es/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://securestamp.online/es/pricing
- group: start
  title: ''
  type: Login
  url: https://securestamp.online/es/login
- group: auth
  href: https://artifacts.apis.io/securestamp-online/security/securestamp-online-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/securestamp-online-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/securestamp-online/security/securestamp-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securestamp-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://securestamp.online/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://securestamp.online/
  reason: no-developer-program
  state: none
created: '2026-11-23'
description: SecureStamp provides AI‑assisted verification of email and message requests, helping individuals and businesses confirm the authenticity of payment, account change, or data‑sharing actions before they act. The platform analyses messages locally, presents evidence, and enables users to authorize or reject actions, aiming to prevent fraud and improve trust in digital communications. It offers personal, business, and agent solutions, with pricing tiers and integrations for developers.
image: https://securestamp.online/brand/og.png
layout: provider
modified: '2026-11-23'
name: SecureStamp
nav: Providers
network: true
overview: 'SecureStamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Email, and Fraud Prevention.


  SecureStamp''s developer surface includes support, pricing, and 13 more developer resources.'
plans:
- name: SecureStamp Plans Pricing
  plan_count: 7
  slug: securestamp-online-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 21.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SecureStamp Domain Security
  slug: securestamp-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SecureStamp Vulnerability Disclosure
  slug: securestamp-online-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: securestamp-online
tags:
- Company
- Artificial Intelligence
- Security
- Email
- Fraud Prevention
website: https://securestamp.online/
---
