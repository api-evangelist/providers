---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/onestop/llms/onestop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onestop-llms.txt
- group: other
  href: https://artifacts.apis.io/onestop/hosts/onestop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onestop-hosts.yml
- group: other
  href: https://artifacts.apis.io/onestop/vendors/onestop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onestop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onestop/security/onestop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onestop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onestop.so
- group: operate
  title: ''
  type: Support
  url: https://onestop.so/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onestop.so/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onestop.so/terms-of-service
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://onestop.so/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://onestop.so/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: OneStop's own llms.txt indexes only the App Store listing, early-access, work, residency, support and legal pages, and onestop.so, its support page and the dossier's probes of api.onestop.so show no API, developer docs or machine-readable contract for this invite-only consumer social app.
  evidence:
  - status: 200
    url: https://www.onestop.so/llms.txt
  - status: 200
    url: https://onestop.so/support
  - status: 200
    url: https://onestop.so/privacy-policy
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OneStop is a local social network from Preempt Technologies, Inc., a Y Combinator company founded in 2025 by Max Raven and Peyton Shields. The invite-only app, starting in New York and available for iPhone and Android, lets adults see what people nearby are up to, publish nearby invitations, requests and offers, and chat, with AI search, feed ranking and post drafting powered by OpenAI and Anthropic. OneStop publishes no public API or developer program.
image: https://cdn.prod.website-files.com/6abbf1a4452ca470161d5b20/6af227412fda9764fcc0f8d6_icon-512.png
layout: provider
modified: '2026-12-23'
name: OneStop
nav: Providers
network: true
overview: 'OneStop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social Network, Local, New York, iOS, and Android.


  OneStop''s developer surface includes support and 9 more developer resources.'
plans:
- name: OneStop Plans Pricing
  plan_count: 0
  slug: onestop-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: OneStop Rate Limits
  slug: onestop-rate-limits
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneStop Domain Security
  slug: onestop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onestop
tags:
- Social Network
- Local
- New York
- iOS
- Android
website: https://www.onestop.so
---
