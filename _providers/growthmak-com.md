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
  href: https://artifacts.apis.io/growthmak-com/llms/growthmak-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthmak-com-llms.txt
- group: other
  href: https://artifacts.apis.io/growthmak-com/hosts/growthmak-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growthmak-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/growthmak-com/vendors/growthmak-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growthmak-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://growthmak.com/team
- group: auth
  href: https://artifacts.apis.io/growthmak-com/security/growthmak-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthmak-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growthmak.com/
- group: company
  title: ''
  type: Blog
  url: https://growthmak.com/blog
- group: operate
  title: ''
  type: Support
  url: https://growthmak.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growthmak.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growthmak.com/privacy-policy
coverage:
  checked: '2026-11-10'
  detail: Growthmak provides marketing services and does not offer a public developer API.
  evidence:
  - status: 200
    url: https://growthmak.com/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Growthmak is a B2B growth marketing agency that builds connected growth engine systems designed to generate qualified demand and measurable business growth. They offer services such as paid media, SEO, conversion rate optimization, marketing automation, and provide a free growth audit to help brands increase qualified leads and pipeline efficiency. Their focus is on delivering more than campaigns, creating sustainable growth engines for clients.
image: https://growthmak.com/opengraph-image.png
layout: provider
modified: '2026-11-10'
name: Growthmak
nav: Providers
network: true
overview: 'Growthmak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Growth Marketing, B2B, Lead Generation, SEO, and Marketing Automation.


  Growthmak''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/growthmak-com/growthmak-com-2026-12-08T213446.png
security:
- kind: domain-security
  name: Growthmak Domain Security
  slug: growthmak-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: growthmak-com
tags:
- Growth Marketing
- B2B
- Lead Generation
- SEO
- Marketing Automation
website: https://growthmak.com/
---
