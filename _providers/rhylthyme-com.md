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
api_count: 0
artifact_total: 1
common:
- group: build
  href: https://artifacts.apis.io/rhylthyme-com/cli/rhylthyme-com-cli.yml
  title: ''
  type: CLI
  url: cli/rhylthyme-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/rhylthyme-com/llms/rhylthyme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rhylthyme-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/rhylthyme-com/well-known/rhylthyme-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rhylthyme-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rhylthyme-com/hosts/rhylthyme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rhylthyme-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rhylthyme-com/vendors/rhylthyme-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rhylthyme-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rhylthyme-com/security/rhylthyme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhylthyme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rhylthyme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rhylthyme.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.rhylthyme.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rhylthyme
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.rhylthyme.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.rhylthyme.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rhylthyme.com/getting-started/quick-start/
created: '2026-11-23'
description: Rhylthyme provides a declarative language and runtime for real‑time scheduling across domains such as cooking, laboratory protocols, events, and fitness. It enables multi‑track schedules with resource constraints, allowing humans to execute, monitor, and adjust complex workflows live. The platform includes tools for validation, analysis, and AI‑assistant integration, and offers iOS apps, web interfaces, and open‑source specifications.
image: https://www.rhylthyme.com/static/og-image.png
layout: provider
modified: '2026-11-23'
name: Rhylthyme
nav: Providers
network: true
overview: 'Rhylthyme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Scheduling, Workflows, Automation, and Open Source.


  Rhylthyme''s developer surface includes CLI, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.9
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rhylthyme Domain Security
  slug: rhylthyme-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rhylthyme-com
tags:
- Scheduling
- Workflows
- Automation
- Open Source
website: https://rhylthyme.com/
---
