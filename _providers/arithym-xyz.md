---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arithym provides a precision math engine accessible via an MCP endpoint. The API requires an API key and OAuth authentication.
  name: Arithym MCP
  slug: arithym-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/arithym-xyz/rate-limits/arithym-xyz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arithym-xyz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arithym-xyz/plans/arithym-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arithym-xyz-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/arithym-xyz/authentication/arithym-xyz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arithym-xyz-authentication.yml
- group: design
  href: https://artifacts.apis.io/arithym-xyz/errors/arithym-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arithym-xyz-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/arithym-xyz/well-known/arithym-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arithym-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/arithym-xyz/hosts/arithym-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arithym-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/arithym-xyz/security/arithym-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arithym-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arithym.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://arithym.xyz/docs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arithym.xyz/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arithym.xyz/legal/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arithym-io
- group: commercial
  href: https://artifacts.apis.io/arithym-xyz/terms/arithym-xyz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arithym-xyz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arithym-xyz/privacy/arithym-xyz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arithym-xyz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arithym-xyz/eligibility/arithym-xyz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arithym-xyz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arithym-xyz/ai-preferences/arithym-xyz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arithym-xyz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arithym-xyz/data-license/arithym-xyz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arithym-xyz-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/arithym-io/arithym-skill
coverage:
  checked: '2026-11-02'
  detail: API requires authentication via OAuth to access the MCP endpoint, preventing contract discovery.
  evidence:
  - status: 200
    url: https://arithym.xyz/.well-known/oauth-protected-resource
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Arithym is a precision math engine and verified scientific reference for AI agents. One connected tool covers everything from basic arithmetic to physics simulations — 209 methods across 22 domains, backed by a curated knowledge base of 981 entries, including 79 CODATA 2022 physics constants with SI dimensional metadata, all 118 elements, 385 exact unit definitions, 52 engineering materials, and 30 exact trigonometric values including radical expressions. One tool call, exact answer, zero token waste.
image: https://arithym.xyz/logo.svg
layout: provider
modified: '2026-11-01'
name: Arithym
nav: Providers
network: true
overview: 'Arithym is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Math, Precision, Engineering, and Science.


  Arithym''s developer surface includes authentication, documentation, and 16 more developer resources.'
plans:
- name: Arithym Plans Pricing
  plan_count: 4
  slug: arithym-xyz-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Arithym Rate Limits
  slug: arithym-xyz-rate-limits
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
    base: 27.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arithym-xyz/arithym-xyz-2026-12-08T192828.png
security:
- kind: authentication
  name: Arithym Authentication
  slug: arithym-xyz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Arithym Domain Security
  slug: arithym-xyz-domain-security
  summary_line: TLSv1.3
slug: arithym-xyz
tags:
- Artificial Intelligence
- Math
- Precision
- Engineering
- Science
website: https://arithym.xyz/
---
