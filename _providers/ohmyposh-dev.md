---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Oh My Posh documentation provides usage guides and configuration details but does not expose a public machine‑readable API specification.
  name: Oh My Posh API
  slug: oh-my-posh-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/ohmyposh-dev/authentication/ohmyposh-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohmyposh-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ohmyposh-dev/llms/ohmyposh-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohmyposh-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/ohmyposh-dev/hosts/ohmyposh-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohmyposh-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/ohmyposh-dev/packages/ohmyposh-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/ohmyposh-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/ohmyposh-dev/packages/ohmyposh-dev-packages.yml
  title: ''
  type: Packages
  url: packages/ohmyposh-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/ohmyposh-dev/security/ohmyposh-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohmyposh-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohmyposh.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://ohmyposh.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://ohmyposh.dev/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/jandedobbeleer/oh-my-posh
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/n7E3DkXssv
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohmyposh.dev/privacy
created: '2026-11-19'
description: Oh My Posh is an open-source, highly customizable prompt engine written in Go, supporting Windows, macOS, Linux, and various shells such as PowerShell, Bash, Zsh, Fish, and more. It provides fast, concurrent segment rendering, a rich set of themes, and integration with package managers like winget, brew, and Scoop. The project is maintained by Jan De Dobbeleer and community contributors, offering extensive documentation, a studio for theme creation, and a vibrant community on GitHub and Discord.
image: https://ohmyposh.dev/img/og-image.png
layout: provider
modified: '2026-11-19'
name: Oh My Posh
nav: Providers
network: true
overview: 'Oh My Posh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Prompt Engine, Open Source, Go, Cross-Platform, and Shell.


  Oh My Posh''s developer surface includes authentication, documentation, engineering blog, GitHub presence, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Oh My Posh Authentication
  slug: ohmyposh-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oh My Posh Domain Security
  slug: ohmyposh-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohmyposh-dev
tags:
- Prompt Engine
- Open Source
- Go
- Cross-Platform
- Shell
website: https://ohmyposh.dev/
---
