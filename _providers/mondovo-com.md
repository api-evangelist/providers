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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mondovo-com/plans/mondovo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mondovo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mondovo-com/llms/mondovo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mondovo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/mondovo-com/well-known/mondovo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mondovo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/mondovo-com/well-known/mondovo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mondovo-com-app-security.txt
- group: auth
  href: https://artifacts.apis.io/mondovo-com/well-known/mondovo-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mondovo-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/mondovo-com/well-known/mondovo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mondovo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mondovo-com/hosts/mondovo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mondovo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mondovo-com/vendors/mondovo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mondovo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mondovo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://mondovo.com/help
- group: auth
  title: ''
  type: Security
  url: https://mondovo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mondovo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mondovo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.mondovo.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://mondovo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mondovo
- group: auth
  href: https://artifacts.apis.io/mondovo-com/security/mondovo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mondovo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mondovo-com/security/mondovo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mondovo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mondovo.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mondovo.com/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Mondovo provides an AI-powered website builder and marketing automation platform for small businesses and agencies. It offers tools such as AI video maker, social media scheduler, WhatsApp Business automation, AI receptionist, CRM, online booking, and online store, aiming to simplify digital presence creation without needing designers or developers.
image: https://site-assets.mondovo.com/sites/123f10d5-3362-4e0b-8092-c89a31d01253/og/mondovo-og-1790971110843.png
layout: provider
modified: '2026-11-19'
name: Mondovo
nav: Providers
network: true
overview: 'Mondovo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, Marketing Automation, Small Business, and Agency.


  Mondovo''s developer surface includes support, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Mondovo Plans Pricing
  plan_count: 3
  slug: mondovo-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 22.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.45
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mondovo Domain Security
  slug: mondovo-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mondovo Vulnerability Disclosure
  slug: mondovo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mondovo-com
tags:
- Artificial Intelligence
- Website Builder
- Marketing Automation
- Small Business
- Agency
website: https://mondovo.com/
---
