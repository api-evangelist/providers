---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API reference not publicly available; site pages are protected by JavaScript challenges and no machine‑readable contract was found.
  name: SaaS Browser API
  slug: saas-browser-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/saasbrowser-com/plans/saasbrowser-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saasbrowser-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/saasbrowser-com/security/saasbrowser-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/saasbrowser-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/saasbrowser-com/llms/saasbrowser-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saasbrowser-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/saasbrowser-com/well-known/saasbrowser-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saasbrowser-com-security.txt
- group: agent
  href: https://artifacts.apis.io/saasbrowser-com/well-known/saasbrowser-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saasbrowser-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/saasbrowser-com/hosts/saasbrowser-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saasbrowser-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saasbrowser-com/vendors/saasbrowser-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saasbrowser-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saasbrowser.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://saasbrowser.com/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saasbrowser.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://saasbrowser.com/en/plans
- group: company
  title: ''
  type: Blog
  url: https://saasbrowser.com/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.saasbrowser.com/
- group: auth
  href: https://artifacts.apis.io/saasbrowser-com/security/saasbrowser-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/saasbrowser-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/saasbrowser-com/security/saasbrowser-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saasbrowser-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saasbrowser.com/
coverage:
  checked: '2026-11-24'
  detail: Main site pages return JavaScript challenges, preventing access to any machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://saasbrowser.com/en
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SaaS Browser is a free search engine and discovery platform that catalogs over 400,000 SaaS products. It helps founders gain traction, assists users in finding and comparing tools, and provides statistics, use‑case guides, and API access for AI assistants. The service offers a free prospect finder, AI‑driven search, and resources for affiliates, bug‑bounty programs, and industry reports.
image: https://assets.saasbrowser.com/assets/saas-browser-og-e0a234d94503d63b552406939547e93875b70adc6c76159516b348e22b2a551d.png
layout: provider
modified: '2026-11-24'
name: SaaS Browser
nav: Providers
network: true
overview: 'SaaS Browser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, B2B, Lead Generation, Artificial Intelligence, and Discovery.


  SaaS Browser''s developer surface includes support, pricing, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: SaaS Browser Plans Pricing
  plan_count: 10
  slug: saasbrowser-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 15.1
      score: 18.2
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SaaS Browser Domain Security
  slug: saasbrowser-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SaaS Browser Vulnerability Disclosure
  slug: saasbrowser-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: saasbrowser-com
tags:
- Software-as-a-Service
- B2B
- Lead Generation
- Artificial Intelligence
- Discovery
website: https://saasbrowser.com/
---
