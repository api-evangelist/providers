---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: deployed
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
  score: 5.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/manus-ai/rate-limits/manus-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/manus-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/manus-ai/plans/manus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/manus-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/manus-ai/llms/manus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/manus-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/manus-ai/well-known/manus-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/manus-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/manus-ai/well-known/manus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/manus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/manus-ai/hosts/manus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/manus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/manus-ai/vendors/manus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/manus-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.manus.im/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manus.im/terms
- group: operate
  title: ''
  type: Support
  url: https://help.manus.im/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.manus.im/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manus.im/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://manus.im/pricing
- group: other
  title: ''
  type: Leadership
  url: https://manus.im/team
- group: company
  title: ''
  type: Blog
  url: https://manus.im/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.manus.im/en/articles/15262100-manus-mcp-connector-setup-guide-for-hubspot
- group: docs
  title: ''
  type: Documentation
  url: https://help.manus.im/
- group: auth
  href: https://artifacts.apis.io/manus-ai/security/manus-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/manus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/manus-ai/security/manus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manus.im
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://manus.im/mcp
  - status: 403
    url: https://status.manus.im/mcp
  - status: 200
    url: https://manus.im
  - status: 200
    url: https://www.hiive.com/securities/manus-ai-stock
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Manus AI is an AI platform that provides tools for creating slides, websites, games, images, music, and video using generative AI. It offers a hands‑on AI experience with a web app, API, and integrations such as Slack, aiming to extend human reach by giving everyone the code to leverage AI in their workflows. The company emphasizes low‑code solutions, customizable agents, and a suite of creative AI products for businesses and individuals.
image: https://files.manuscdn.com/webapp/media/ogBanner.png
layout: provider
modified: '2026-12-15'
name: Manus Ai
nav: Providers
network: true
overview: 'Manus Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Generative AI, Low-Code, Creative Tools, and Platform.


  Manus Ai''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Manus Ai Plans Pricing
  plan_count: 6
  slug: manus-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Manus Ai Rate Limits
  slug: manus-ai-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 17.9
      score: 25.4
      weight: 0.15
    base: 29.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.0
    catalog_earned_first_party: 20.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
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
  name: Manus Ai Domain Security
  slug: manus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Manus Ai Vulnerability Disclosure
  slug: manus-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: manus-ai
tags:
- Artificial Intelligence
- Generative AI
- Low-Code
- Creative Tools
- Platform
website: https://manus.im
---
