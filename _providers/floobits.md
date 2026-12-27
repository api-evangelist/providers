---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: build
  title: Floobits on GitHub
  type: GitHubOrganization
  url: https://github.com/Floobits
- group: build
  href: https://artifacts.apis.io/floobits/packages/floobits-packages.yml
  title: Published packages (flootty on PyPI)
  type: Packages
  url: packages/floobits-packages.yml
- group: build
  href: https://artifacts.apis.io/floobits/cli/floobits-cli.yml
  title: flootty shared-terminal CLI
  type: CLI
  url: cli/floobits-cli.yml
created: '2026-07-17'
description: Floobits was a real-time collaborative code editing service — "remote collaboration tools for dev teams, work together, apart." It shipped editor plugins for Sublime Text, Vim, Neovim, Emacs, Atom, and the IntelliJ family of IDEs, plus flootty, a shared-terminal tool for pair terminal sessions. Plugins connected editors to shared Floobits workspaces where multiple developers edited the same files and terminals in real time over a synchronizing backend (built on a diff-match-patch model). Surfaced as an a16z portfolio company and added to the API Evangelist network. As of 2026-07-19 the hosted service at floobits.com no longer resolves in DNS and the GitHub org has had no activity since December 2022; the open-source editor plugins and the flootty PyPI package remain the durable public surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/floobits.png
layout: provider
modified: '2026-07-19'
name: Floobits
nav: Providers
network: true
overview: 'Floobits is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Developer Tools, Real-Time, and Code Editors.


  Floobits'' developer surface includes CLI and 2 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.04
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floobits/floobits-2026-07-25T214819.png
slug: floobits
tags:
- Company
- Collaboration
- Developer Tools
- Real-Time
- Code Editors
- Pair Programming
- Remote Work
---
