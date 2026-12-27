---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
- description: Open-source ad agent for LinkedIn and Google Ads.
  name: Adwarp API
  slug: adwarp-api
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/adwarp-dev/cli/adwarp-dev-cli.yml
  title: ''
  type: CLI
  url: cli/adwarp-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/adwarp-dev/changelog/adwarp-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/adwarp-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/adwarp-dev/authentication/adwarp-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adwarp-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/adwarp-dev/llms/adwarp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adwarp-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/adwarp-dev/hosts/adwarp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adwarp-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/adwarp-dev/vendors/adwarp-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adwarp-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/adwarp-dev/packages/adwarp-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/adwarp-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/adwarp-dev/packages/adwarp-dev-packages.yml
  title: ''
  type: Packages
  url: packages/adwarp-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adwarp.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adwarp.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://adwarp.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://adwarp.dev/changelog
- group: auth
  href: https://artifacts.apis.io/adwarp-dev/security/adwarp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adwarp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adwarp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://adwarp.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://adwarp.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://adwarp.dev/docs/install
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adwarp-dev
- group: commercial
  href: https://artifacts.apis.io/adwarp-dev/terms/adwarp-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adwarp-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adwarp-dev/privacy/adwarp-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adwarp-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adwarp-dev/eligibility/adwarp-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adwarp-dev-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adwarp-dev/adwarp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adwarp-dev/paid-ads-skills
coverage:
  checked: '2026-11-01'
  detail: The public documentation is readable HTML but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://adwarp.dev/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Adwarp is an open-source terminal-based agent that lets you manage LinkedIn Ads and Google Ads via CLI, supporting AI assistants like Claude, Codex, Cursor. It runs locally, requires no spending until you activate campaigns, and is free to use.
image: https://adwarp.dev/opengraph-image?c37986d9b13e3ab6
layout: provider
modified: '2026-10-31'
name: Adwarp
nav: Providers
network: true
overview: 'Adwarp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Open Source, CLI, LinkedIn, and Google Ads.


  Adwarp''s developer surface includes CLI, changelog, authentication, pricing, documentation, API reference, getting-started guide, and 16 more developer resources.'
plans:
- name: Adwarp Plans Pricing
  plan_count: 0
  slug: adwarp-dev-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Adwarp Rate Limits
  slug: adwarp-dev-rate-limits
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 28.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.58
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.1
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adwarp-dev/adwarp-dev-2026-12-08T091313.png
security:
- kind: authentication
  name: Adwarp Authentication
  slug: adwarp-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Adwarp Domain Security
  slug: adwarp-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: adwarp-dev
tags:
- Advertising
- Open Source
- CLI
- LinkedIn
- Google Ads
website: https://adwarp.dev/
---
