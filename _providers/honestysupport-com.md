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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/honestysupport-com/llms/honestysupport-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honestysupport-com-llms.txt
- group: other
  href: https://artifacts.apis.io/honestysupport-com/hosts/honestysupport-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honestysupport-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://honestysupport.com/blog/category/security
- group: start
  title: ''
  type: Login
  url: https://honestysupport.com/account/login
- group: auth
  href: https://artifacts.apis.io/honestysupport-com/security/honestysupport-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honestysupport-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://honestysupport.com/it
- group: docs
  title: ''
  type: Documentation
  url: https://honestysupport.com/it
- group: docs
  title: ''
  type: APIReference
  url: https://honestysupport.com/it
- group: start
  title: ''
  type: GettingStarted
  url: https://honestysupport.com/it#book
- group: operate
  title: ''
  type: Support
  url: https://honestysupport.com/it/contacts
- group: company
  title: ''
  type: Blog
  url: https://honestysupport.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honestysupport.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honestysupport.com/privacy
coverage:
  checked: '2026-11-11'
  detail: No public API documentation or machine‑readable contract was found; the API reference URL redirects and returns 404.
  evidence:
  - status: 308
    url: https://honestysupport.com/api
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Honesty Support provides remote IT support services, offering real technicians via call, text, or screen sharing. Customers can quickly get help for Windows, Wi‑Fi, email, printers, phones, and even cryptocurrency wallet issues. The service emphasizes no‑download solutions, immediate assistance, and flexible payment options including crypto. It also offers live coding workshops and AI‑agent‑mediated support, aiming to deliver fast, reliable tech help for individuals and businesses.
image: https://honestysupport.com/static/og/honestysupport-offer.png?v=2026100117
layout: provider
modified: '2026-11-11'
name: Honesty Support
nav: Providers
network: true
overview: 'Honesty Support is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IT Support, Remote Services, Cryptocurrency, Live Workshops, and AI Agents.


  Honesty Support''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 8 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.19
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honestysupport-com/honestysupport-com-2026-12-08T214938.png
security:
- kind: domain-security
  name: Honesty Support Domain Security
  slug: honestysupport-com-domain-security
  summary_line: DMARC
slug: honestysupport-com
tags:
- IT Support
- Remote Services
- Cryptocurrency
- Live Workshops
- AI Agents
website: https://honestysupport.com/it
---
