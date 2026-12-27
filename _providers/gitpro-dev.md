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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gitpro provides a simple solution to manage consistent Git identity information across repositories.
  name: Gitpro API
  slug: gitpro-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gitpro-dev/llms/gitpro-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitpro-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/gitpro-dev/hosts/gitpro-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gitpro-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitpro-dev/vendors/gitpro-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gitpro-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/sandeepshelke/gitpro/blob/main/docs/guide.md
- group: auth
  href: https://artifacts.apis.io/gitpro-dev/security/gitpro-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitpro-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitpro.dev/
- group: auth
  href: https://artifacts.apis.io/gitpro-dev/security/gitpro-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitpro-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitpro.dev/
created: '2026-12-24'
description: gitpro provides a simple solution to manage consistent Git identity information across repositories. It ensures each GitHub and GitLab repo uses the correct name, email, and SSH key, preventing AI agents or developers from committing under the wrong identity. The service offers a quick‑start guide, command‑line tools, and integrations that automate identity configuration for any project.
image: https://gitpro.dev/og-image.png
layout: provider
modified: '2026-12-24'
name: gitpro
nav: Providers
network: true
overview: 'gitpro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Version Control, Identity, CLI, Automation, and Open Source.


  gitpro''s developer surface includes documentation and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: gitpro Domain Security
  slug: gitpro-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gitpro-dev
tags:
- Version Control
- Identity
- CLI
- Automation
- Open Source
website: https://gitpro.dev/
---
