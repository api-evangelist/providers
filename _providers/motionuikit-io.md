---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    auth_clarity: false
    cli: half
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MotionUIKit provides a React animation component library with a CLI and a local MCP server. Documentation is available at the docs site.
  name: MotionUIKit API
  slug: motionuikit-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/motionuikit-io/plans/motionuikit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motionuikit-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/motionuikit-io/cli/motionuikit-io-cli.yml
  title: ''
  type: CLI
  url: cli/motionuikit-io-cli.yml
- group: agent
  href: https://artifacts.apis.io/motionuikit-io/llms/motionuikit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motionuikit-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/motionuikit-io/well-known/motionuikit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motionuikit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/motionuikit-io/hosts/motionuikit-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motionuikit-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/motionuikit-io/vendors/motionuikit-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motionuikit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/motionuikit-io/packages/motionuikit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/motionuikit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/motionuikit-io/packages/motionuikit-io-packages.yml
  title: ''
  type: Packages
  url: packages/motionuikit-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motionuikit.io/docs/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motionuikit.io/docs/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://motionuikit.io/pricing
- group: start
  title: ''
  type: Login
  url: https://motionuikit.io/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://motionuikit.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://motionuikit.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://motionuikit.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://motionuikit.io/docs/project-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/motionuikit
- group: auth
  href: https://artifacts.apis.io/motionuikit-io/security/motionuikit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motionuikit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motionuikit.io
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://motionuikit.io/api/mcp
  - status: 200
    url: https://motionuikit.io
  reason: partner-login
  state: gated
created: '2026-12-13'
description: MotionUIKit provides a React animation component library with a CLI and a local MCP server for generating animated UI kits and AI website prompts. Users can install the library via npm, explore components, and run the CLI to generate code snippets or launch a local server for previewing animations.
image: https://motionuikit.io/og
layout: provider
modified: '2026-12-13'
name: MotionUIKit
nav: Providers
network: true
overview: 'MotionUIKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI Components, Animated UI, Templates, Dashboards, and React Library.


  MotionUIKit''s developer surface includes CLI, pricing, documentation, changelog, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: MotionUIKit Plans Pricing
  plan_count: 4
  slug: motionuikit-io-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.4
      score: 10.2
      weight: 0.15
    base: 29.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MotionUIKit Domain Security
  slug: motionuikit-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: motionuikit-io
tags:
- UI Components
- Animated UI
- Templates
- Dashboards
- React Library
- Design Tools
website: https://motionuikit.io
---
