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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/argument-computer-corporation/cli/argument-computer-corporation-cli.yml
  title: ''
  type: CLI
  url: cli/argument-computer-corporation-cli.yml
- group: agent
  href: https://artifacts.apis.io/argument-computer-corporation/llms/argument-computer-corporation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/argument-computer-corporation-llms.txt
- group: other
  href: https://artifacts.apis.io/argument-computer-corporation/hosts/argument-computer-corporation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/argument-computer-corporation-hosts.yml
- group: other
  href: https://artifacts.apis.io/argument-computer-corporation/vendors/argument-computer-corporation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/argument-computer-corporation-vendors.yml
- group: build
  href: https://artifacts.apis.io/argument-computer-corporation/packages/argument-computer-corporation-packages.yml
  title: ''
  type: SDKs
  url: packages/argument-computer-corporation-packages.yml
- group: build
  href: https://artifacts.apis.io/argument-computer-corporation/packages/argument-computer-corporation-packages.yml
  title: ''
  type: Packages
  url: packages/argument-computer-corporation-packages.yml
- group: auth
  href: https://artifacts.apis.io/argument-computer-corporation/security/argument-computer-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argument-computer-corporation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://argument.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.argument.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.argument.xyz/02-setup.html
- group: company
  title: ''
  type: Blog
  url: https://argument.xyz/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://argument.xyz/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argumentcomputer
- group: operate
  title: ''
  type: Support
  url: https://zulip.argument.xyz
- group: other
  title: ''
  type: Leadership
  url: https://argument.xyz/team
coverage:
  checked: '2026-12-09'
  detail: Argument ships open-source Lean 4 and Rust tooling (the ix proof-carrying-code protocol and the Lurk REPL, installed from source with cargo) and runs no hosted API of its own; docs.argument.xyz is a language manual, no OpenAPI/AsyncAPI/GraphQL contract was found on argument.xyz or docs.argument.xyz, and zulip.argument.xyz is a Zulip community chat tenant.
  evidence:
  - status: 200
    url: https://docs.argument.xyz/02-setup.html
  - status: 404
    url: https://argument.xyz/pricing
  - status: 403
    url: https://zulip.argument.xyz/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Argument Computer Corporation provides proof‑carrying code for Lean 4 and the ix protocol, which creates zero‑knowledge certificates that certify programs were built correctly and without bugs. The certificates are portable, trustless, and can be verified in under 100 ms, supporting developers who need formally verified software. All of the work is open‑source and permissively licensed.
image: https://argument.xyz/social-preview.png
layout: provider
modified: '2026-12-09'
name: Argument Computer Corporation
nav: Providers
network: true
overview: 'Argument Computer Corporation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Zero-Knowledge Proofs, Lean, Certified Computing, and Open Source.


  Argument Computer Corporation''s developer surface includes CLI, documentation, getting-started guide, engineering blog, support, and 10 more developer resources.'
plans:
- name: Argument Computer Corporation Plans Pricing
  plan_count: 0
  slug: argument-computer-corporation-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Argument Computer Corporation Rate Limits
  slug: argument-computer-corporation-rate-limits
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Argument Computer Corporation Domain Security
  slug: argument-computer-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: argument-computer-corporation
tags:
- Zero-Knowledge Proofs
- Lean
- Certified Computing
- Open Source
website: https://argument.xyz
---
