---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PitchBoost Agentic Access
  operation_count: 1
  slug: pitchboost-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Generate PitchBoost decks programmatically via REST.
  name: PitchBoost API
  slug: pitchboost-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/pitchboost-ai/agentic-access/pitchboost-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pitchboost-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pitchboost-ai/plans/pitchboost-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchboost-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pitchboost-ai/rules/pitchboost-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pitchboost-ai-rules.yml
- group: operate
  href: https://artifacts.apis.io/pitchboost-ai/changelog/pitchboost-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pitchboost-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/pitchboost-ai/errors/pitchboost-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pitchboost-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pitchboost-ai/conformance/pitchboost-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pitchboost-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pitchboost-ai/llms/pitchboost-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchboost-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pitchboost-ai/well-known/pitchboost-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitchboost-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pitchboost-ai/hosts/pitchboost-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pitchboost-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchboost-ai/vendors/pitchboost-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pitchboost-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pitchboost.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.pitchboost.ai/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://pitchboost.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://pitchboost.ai/presentations/training-presentation
- group: docs
  title: ''
  type: APIReference
  url: https://app.pitchboost.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/pitchboost-ai/authentication/pitchboost-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pitchboost-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pitchboost-ai/security/pitchboost-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pitchboost-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pitchboost-ai/security/pitchboost-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitchboost-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchboost-ai/security/pitchboost-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchboost-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchboost.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://pitchboost.ai/features/api-and-mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchboost.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://pitchboost.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchboost.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchboost.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://pitchboost.ai/help
created: '2026-11-21'
description: PitchBoost is an AI‑powered presentation tool that redesigns existing PowerPoint decks and builds new pitch decks in a company’s own brand. Founded in 2026 and operated by ARK Holdings, LLC in Oregon, it offers a free plan for one deck per month and paid plans with higher slide limits, analytics, and team permissions. The service integrates with ChatGPT, Claude, and other AI models, and provides a REST API and MCP server for developers.
image: https://pitchboost.ai/opengraph-image-35z9bs?9ab512d0c6e85e1f
layout: provider
modified: '2026-11-21'
name: PitchBoost
nav: Providers
network: true
overview: 'PitchBoost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Deck Builder, Software-as-a-Service, and Oregon.


  The PitchBoost catalog on APIs.io includes 1 Spectral governance ruleset.


  PitchBoost''s developer surface includes changelog, getting-started guide, API reference, authentication, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: PitchBoost Plans Pricing
  plan_count: 2
  slug: pitchboost-ai-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: PitchBoost API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: pitchboost-ai-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 34.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PitchBoost Authentication
  slug: pitchboost-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PitchBoost Domain Security
  slug: pitchboost-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PitchBoost Vulnerability Disclosure
  slug: pitchboost-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PitchBoost Trust Center
  slug: pitchboost-ai-trust-center
  summary_line: trust center published
slug: pitchboost-ai
tags:
- Artificial Intelligence
- Presentation
- Deck Builder
- Software-as-a-Service
- Oregon
website: https://pitchboost.ai/
---
