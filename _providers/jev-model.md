---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted decision endpoint on jevmodel.net that evaluates a state (text, JSON object, array of text, or PNG/JPEG image) against typed questions (choice, score, noul) in parallel and returns structured a
  name: Jev Model SystemOne API
  slug: jev-model-systemone-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/jev-model/rate-limits/jev-model-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jev-model-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jev-model/plans/jev-model-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jev-model-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/jev-model/authentication/jev-model-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jev-model-authentication.yml
- group: design
  href: https://artifacts.apis.io/jev-model/errors/jev-model-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/jev-model-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/jev-model/llms/jev-model-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jev-model-llms.txt
- group: other
  href: https://artifacts.apis.io/jev-model/hosts/jev-model-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/jev-model-hosts.yml
- group: other
  href: https://artifacts.apis.io/jev-model/vendors/jev-model-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/jev-model-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jevmodel.net/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://jevmodel.net/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jevmodel.net/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jevmodel.net/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jev-ai
- group: company
  title: ''
  type: Blog
  url: https://jevmodel.net/blog
- group: auth
  href: https://artifacts.apis.io/jev-model/security/jev-model-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jev-model-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jevmodel.net
- group: docs
  title: ''
  type: Documentation
  url: https://jevmodel.net/docs
created: '2026-12-14'
description: Jev Model (jevmodel.net) is an independently operated decision API service that exposes TypeSafe Jev and dozens of other providers decision models behind one endpoint, POST https://jevmodel.net/v1/systemone. Developers send a state (text, JSON, arrays of text or images) with typed choice, score and yes/no questions and receive probabilities and confidence their code can branch on. It sells credit plans, offers a playground, and publishes an agent skill for coding agents. The site states it is not affiliated with or endorsed by TypeSafe.
image: https://jevmodel.net/og.png
layout: provider
modified: '2026-12-21'
name: Jev Model
nav: Providers
network: true
overview: 'Jev Model is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Decision-Making, Free, and Classification.


  Jev Model''s developer surface includes authentication, sandbox, pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Jev Model Plans Pricing
  plan_count: 3
  slug: jev-model-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Jev Model Rate Limits
  slug: jev-model-rate-limits
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.61
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.6
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Jev Model Authentication
  slug: jev-model-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Jev Model Domain Security
  slug: jev-model-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: jev-agent
  slug: jev-model-jev-agent-skill
  url: https://artifacts.apis.io/jev-model/skills/jev-model-jev-agent-skill.md
slug: jev-model
tags:
- Company
- Artificial Intelligence
- Decision-Making
- Free
- Classification
- Decision Models
website: https://jevmodel.net
---
