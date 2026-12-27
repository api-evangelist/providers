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
  href: https://artifacts.apis.io/koder/plans/koder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koder-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/koder/conformance/koder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koder-conformance.yml
- group: auth
  href: https://artifacts.apis.io/koder/well-known/koder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/koder-security.txt
- group: agent
  href: https://artifacts.apis.io/koder/well-known/koder-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koder-well-known.yml
- group: other
  href: https://artifacts.apis.io/koder/hosts/koder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koder-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://koder.com/Security
- group: auth
  href: https://artifacts.apis.io/koder/security/koder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/koder-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/koder/security/koder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koder.com
- group: docs
  title: ''
  type: Documentation
  url: https://koder.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://koder.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://koder.com/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://koder.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koder.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://koder.com/blog
- group: company
  title: ''
  type: Careers
  url: https://koder.com/careers
- group: operate
  title: ''
  type: Support
  url: https://koder.com/faq
coverage:
  checked: '2026-12-05'
  detail: The provider's website and docs contain no machine‑readable API specification such as OpenAPI, GraphQL SDL, or AsyncAPI.
  evidence:
  - status: 200
    url: https://koder.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Koder provides an AI‑powered platform that lets users describe ideas in natural language and have autonomous agents build websites, apps, games, and other digital products. The service offers a no‑code experience, handling design, development, and deployment, while allowing real‑time previews and iterative changes. It targets entrepreneurs, creators, and businesses seeking rapid prototyping without technical expertise, emphasizing speed, affordability, and flexibility.
layout: provider
modified: '2026-12-05'
name: Koder
nav: Providers
network: true
overview: 'Koder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, No-Code, Platform, and Automation.


  Koder''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: Koder Plans Pricing
  plan_count: 6
  slug: koder-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 25.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koder/koder-2026-12-08T223212.png
security:
- kind: domain-security
  name: Koder Domain Security
  slug: koder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Koder Vulnerability Disclosure
  slug: koder-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: koder
tags:
- Company
- Artificial Intelligence
- No-Code
- Platform
- Automation
website: https://koder.com
---
