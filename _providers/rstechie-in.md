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
- description: API documentation is referenced on the portal but no machine-readable contract could be retrieved.
  name: RS-Techie API
  slug: rs-techie-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/rstechie-in/security/rstechie-in-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rstechie-in-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/rstechie-in/llms/rstechie-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rstechie-in-llms.txt
- group: auth
  href: https://artifacts.apis.io/rstechie-in/well-known/rstechie-in-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rstechie-in-security.txt
- group: auth
  href: https://artifacts.apis.io/rstechie-in/well-known/rstechie-in-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rstechie-in-my-security.txt
- group: agent
  href: https://artifacts.apis.io/rstechie-in/well-known/rstechie-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rstechie-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/rstechie-in/hosts/rstechie-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rstechie-in-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rstechie.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rstechie.in/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://my.rstechie.in/login
- group: company
  title: ''
  type: Blog
  url: https://rstechie.in/blog
- group: auth
  href: https://artifacts.apis.io/rstechie-in/security/rstechie-in-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rstechie-in-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rstechie-in/security/rstechie-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rstechie-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rstechie.in/
created: '2026-11-24'
description: RS-Techie is an AI-powered digital marketing and automation agency offering WhatsApp marketing, AI lead-gen chatbots, lead nurture CRM, landing pages, AI SEO content, managed ads, custom web design, automation workflows, software tools, and mobile apps. It provides comprehensive digital solutions for businesses to enhance online presence and customer engagement.
image: https://rstechie.in/assets/images/hero_green_tech.webp
layout: provider
modified: '2026-11-24'
name: RS-Techie
nav: Providers
network: true
overview: 'RS-Techie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Marketing, Artificial Intelligence, Automation, and CRM.


  RS-Techie''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RS-Techie Domain Security
  slug: rstechie-in-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: RS-Techie Vulnerability Disclosure
  slug: rstechie-in-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rstechie-in
tags:
- Company
- Digital Marketing
- Artificial Intelligence
- Automation
- CRM
website: https://rstechie.in/
---
