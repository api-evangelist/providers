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
  href: https://artifacts.apis.io/freebuff/plans/freebuff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freebuff-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freebuff/llms/freebuff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freebuff-llms.txt
- group: auth
  href: https://artifacts.apis.io/freebuff/well-known/freebuff-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freebuff-security.txt
- group: agent
  href: https://artifacts.apis.io/freebuff/well-known/freebuff-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freebuff-well-known.yml
- group: other
  href: https://artifacts.apis.io/freebuff/hosts/freebuff-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freebuff-hosts.yml
- group: other
  href: https://artifacts.apis.io/freebuff/vendors/freebuff-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freebuff-vendors.yml
- group: build
  href: https://artifacts.apis.io/freebuff/packages/freebuff-packages.yml
  title: ''
  type: SDKs
  url: packages/freebuff-packages.yml
- group: build
  href: https://artifacts.apis.io/freebuff/packages/freebuff-packages.yml
  title: ''
  type: Packages
  url: packages/freebuff-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://freebuff.com/trust
- group: auth
  title: ''
  type: Security
  url: https://freebuff.com/ads/security
- group: start
  title: ''
  type: GettingStarted
  url: https://freebuff.com/blog/buffy-free-ai-assistant-that-automates-your-daily-life-without-setup-2026
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.freebuff.page
- group: auth
  href: https://artifacts.apis.io/freebuff/security/freebuff-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freebuff-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freebuff/security/freebuff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freebuff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freebuff.com
- group: company
  title: ''
  type: Blog
  url: https://freebuff.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freebuff.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freebuff.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://freebuff.com/docs
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are rendered as a single-page JavaScript app with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://freebuff.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: Freebuff provides a free AI assistant platform that helps users automate tasks, generate code, answer questions, and create content across devices. The service offers a coding agent, chat assistant, website builder, and various productivity tools, all aimed at making AI accessible without cost. It targets developers, creators, and everyday users seeking to streamline workflows with AI-driven automation.
image: https://freebuff.com/opengraph-image.png?v=2026-12-07-suite-2
layout: provider
modified: '2026-12-16'
name: Freebuff
nav: Providers
network: true
overview: 'Freebuff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Productivity, and Developer Tools.


  Freebuff''s developer surface includes getting-started guide, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: Freebuff Plans Pricing
  plan_count: 4
  slug: freebuff-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 25.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 27.1
  provenance:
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
  name: Freebuff Domain Security
  slug: freebuff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Freebuff Vulnerability Disclosure
  slug: freebuff-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freebuff
tags:
- Company
- Artificial Intelligence
- Automation
- Productivity
- Developer Tools
website: https://freebuff.com
---
