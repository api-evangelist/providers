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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gtdbrain-com/plans/gtdbrain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtdbrain-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/gtdbrain-com/security/gtdbrain-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gtdbrain-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gtdbrain-com/llms/gtdbrain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtdbrain-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gtdbrain-com/well-known/gtdbrain-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gtdbrain-com-security.txt
- group: auth
  href: https://artifacts.apis.io/gtdbrain-com/well-known/gtdbrain-com-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gtdbrain-com-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/gtdbrain-com/well-known/gtdbrain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gtdbrain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gtdbrain-com/hosts/gtdbrain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtdbrain-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtdbrain.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gtdbrain.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtdbrain.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gtdbrain.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://gtdbrain.com/blog
- group: auth
  href: https://artifacts.apis.io/gtdbrain-com/security/gtdbrain-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gtdbrain-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gtdbrain-com/security/gtdbrain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtdbrain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtdbrain.com/
coverage:
  checked: '2026-11-11'
  detail: The provider's website and docs contain no public API documentation or machine‑readable contract.
  evidence:
  - status: 0
    url: https://api.gtdbrain.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: GTD Brain is an AI‑powered productivity app that helps users implement the Getting Things Done methodology. It captures tasks, lets an AI sort them into next actions, and supports web, iOS and Android platforms. The service aims to provide a calmer way to get things done, offering features like AI‑driven task sorting, weekly reviews, and cross‑platform syncing.
image: https://gtdbrain.com/opengraph-image?be6da9078189c9d9
layout: provider
modified: '2026-11-10'
name: GTD Brain
nav: Providers
network: true
overview: 'GTD Brain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, GTD, Artificial Intelligence, Task Management, and Cross-Platform.


  GTD Brain''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: GTD Brain Plans Pricing
  plan_count: 2
  slug: gtdbrain-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.0
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/gtdbrain-com/gtdbrain-com-2026-12-08T213504.png
security:
- kind: domain-security
  name: GTD Brain Domain Security
  slug: gtdbrain-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: GTD Brain Vulnerability Disclosure
  slug: gtdbrain-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gtdbrain-com
tags:
- Productivity
- GTD
- Artificial Intelligence
- Task Management
- Cross-Platform
website: https://gtdbrain.com/
---
