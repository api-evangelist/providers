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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for messaging services (undocumented)
  name: Messaging API
  slug: messaging-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tango-networks/llms/tango-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tango-networks-llms.txt
- group: agent
  href: https://artifacts.apis.io/tango-networks/well-known/tango-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tango-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/tango-networks/hosts/tango-networks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tango-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/tango-networks/vendors/tango-networks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tango-networks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tango-networks.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.tango-networks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tango-networks.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tango-networks.com/plans
- group: company
  title: ''
  type: Blog
  url: https://tango-networks.com/blog
- group: auth
  href: https://artifacts.apis.io/tango-networks/security/tango-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tango-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tango-networks.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://exchange.tango-networks.com/mcp
  - status: 200
    url: https://tango-networks.com
  reason: partner-login
  state: gated
created: '2026-12-20'
description: Tango Networks provides business‑focused mobile communication solutions that integrate with unified communications platforms. Their offerings include Tango Extend, enterprise text messaging, and a suite of control, compliance, and sustainability tools designed for enterprises. The company is ISO/IEC 27001:2022 certified and emphasizes secure, intelligent mobile communications for customers and employees alike.
image: https://taxatchvulrdffmncqeb.supabase.co/storage/v1/object/public/images/brand/social/og-tango-networks-1200x630.png
layout: provider
modified: '2026-12-20'
name: Tango Networks
nav: Providers
network: true
overview: 'Tango Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Communications, Enterprise, and Security.


  Tango Networks'' developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tango Networks Domain Security
  slug: tango-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tango-networks
tags:
- Company
- Mobile
- Communications
- Enterprise
- Security
website: https://tango-networks.com
---
