---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 10.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Customer-only service that Cloud-metered Boson sessions authenticate against with an organization API key to verify licenses and meter consumption; it also hosts the customer portal for usage, access '
  name: Partcl Licensing and Billing Service
  slug: partcl-licensing-and-billing
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/partcl/plans/partcl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partcl-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/partcl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/partcl/cli/partcl-cli.yml
  title: ''
  type: CLI
  url: cli/partcl-cli.yml
- group: auth
  href: https://artifacts.apis.io/partcl/authentication/partcl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partcl-authentication.yml
- group: other
  href: https://artifacts.apis.io/partcl/hosts/partcl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/partcl-hosts.yml
- group: build
  href: https://artifacts.apis.io/partcl/integrations/partcl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/partcl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/partcl/vendors/partcl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/partcl-vendors.yml
- group: build
  href: https://artifacts.apis.io/partcl/packages/partcl-packages.yml
  title: ''
  type: SDKs
  url: packages/partcl-packages.yml
- group: build
  href: https://artifacts.apis.io/partcl/packages/partcl-packages.yml
  title: ''
  type: Packages
  url: packages/partcl-packages.yml
- group: auth
  href: https://artifacts.apis.io/partcl/security/partcl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partcl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partcl.com/
- group: company
  title: ''
  type: Blog
  url: https://partcl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/partcleda
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partcl.com/privacy
- group: start
  title: ''
  type: Login
  url: https://api.partcl.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/partcl
- group: company
  title: ''
  type: About
  url: https://partcl.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://partcl.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://partcl.com/privacy
created: '2026-12-23'
description: Partcl, Inc. builds GPU-native electronic design automation (EDA) tools for chip design. Its Boson toolchain runs synthesis, placement, clock-tree synthesis, static timing analysis with crosstalk, gate sizing and buffer insertion on the GPU, alongside Nucleus (a physical-design database and parser suite) and RTL Super Optimization (AI-driven RTL design-space exploration). Boson is a licensed command-line tool that runs on customer hardware and is metered against a customer-only licensing and billing service at api.partcl.com; Partcl publishes no public developer API, but ships provider-authored Claude Code agent skills for driving Boson. Backed by Khosla Ventures and Y Combinator.
image: https://partcl.com/logo.png
layout: provider
modified: '2026-12-23'
name: Partcl
nav: Providers
network: true
overview: 'Partcl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EDA, Chip Design, Semiconductors, and GPU Computing.


  Partcl''s developer surface includes CLI, authentication, engineering blog, and 16 more developer resources.'
plans:
- name: Partcl Plans Pricing
  plan_count: 1
  slug: partcl-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Partcl Rate Limits
  slug: partcl-rate-limits
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 23.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 4.8
  provenance:
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Partcl Authentication
  slug: partcl-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Partcl Domain Security
  slug: partcl-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: boson-close-timing
  slug: partcl-boson-close-timing
  url: https://artifacts.apis.io/partcl/skills/partcl-boson-close-timing.md
- name: boson-diagnose
  slug: partcl-boson-diagnose
  url: https://artifacts.apis.io/partcl/skills/partcl-boson-diagnose.md
- name: boson-explore
  slug: partcl-boson-explore
  url: https://artifacts.apis.io/partcl/skills/partcl-boson-explore.md
- name: boson-help
  slug: partcl-boson-help
  url: https://artifacts.apis.io/partcl/skills/partcl-boson-help.md
- name: boson-rtl-optimize
  slug: partcl-boson-rtl-optimize
  url: https://artifacts.apis.io/partcl/skills/partcl-boson-rtl-optimize.md
slug: partcl
tags:
- Company
- EDA
- Chip Design
- Semiconductors
- GPU Computing
- Static Timing Analysis
- Agent Skills
website: https://partcl.com/
---
