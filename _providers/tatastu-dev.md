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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tatastu-dev/llms/tatastu-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tatastu-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/tatastu-dev/well-known/tatastu-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tatastu-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/tatastu-dev/well-known/tatastu-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tatastu-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tatastu-dev/hosts/tatastu-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tatastu-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tatastu-dev/vendors/tatastu-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tatastu-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/tatastu-dev/packages/tatastu-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/tatastu-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/tatastu-dev/packages/tatastu-dev-packages.yml
  title: ''
  type: Packages
  url: packages/tatastu-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tatastu.dev/terms/
- group: auth
  title: ''
  type: Security
  url: https://tatastu.dev/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tatastu.dev/privacy/
- group: company
  title: ''
  type: Blog
  url: https://tatastu.dev/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tatastu
- group: auth
  href: https://artifacts.apis.io/tatastu-dev/security/tatastu-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tatastu-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tatastu-dev/security/tatastu-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tatastu-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tatastu.dev/
coverage:
  checked: '2026-11-25'
  detail: Tatastu is a local‑first macOS app with no public API surface.
  evidence:
  - status: 200
    url: https://tatastu.dev/
  reason: tenant-only
  state: none
created: '2026-11-25'
description: Tatastu is a free, local‑first macOS application that lets developers run multiple AI coding agents side‑by‑side. It supports Claude Code, OpenAI Codex, OpenCode Go and local models, each in its own git worktree, with features like a Canvas for sketching, a Writing Studio, live preview, voice input, and agent checks. The app runs entirely on the user’s machine, keeping code and data private while enabling powerful AI‑assisted development.
image: https://tatastu.dev/og/card.png?v=2
layout: provider
modified: '2026-11-25'
name: Tatastu
nav: Providers
network: true
overview: 'Tatastu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, macOS, Desktop App, and Open Source.


  Tatastu''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tatastu Domain Security
  slug: tatastu-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tatastu Vulnerability Disclosure
  slug: tatastu-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tatastu-dev
tags:
- Company
- Artificial Intelligence
- macOS
- Desktop App
- Open Source
- Developer Tools
website: https://tatastu.dev/
---
