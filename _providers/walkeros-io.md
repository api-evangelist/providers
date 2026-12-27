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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented at walkerOS documentation site. No machine‑readable contract found.
  name: walkerOS API
  slug: walkeros-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/walkeros-io/cli/walkeros-io-cli.yml
  title: ''
  type: CLI
  url: cli/walkeros-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/walkeros-io/authentication/walkeros-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walkeros-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/walkeros-io/llms/walkeros-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walkeros-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/walkeros-io/well-known/walkeros-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/walkeros-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/walkeros-io/hosts/walkeros-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/walkeros-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/walkeros-io/vendors/walkeros-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/walkeros-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/walkeros-io/security/walkeros-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walkeros-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walkeros.io/
- group: docs
  title: ''
  type: Documentation
  url: https://walkeros.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://walkeros.io/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://walkeros.io/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elbwalker
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elbwalker.com/legal/privacy/
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly accessible but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://walkeros.io/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: walkerOS Flow provides an open‑source, code‑first tag management platform that lets teams replace traditional tag managers with self‑hosted JavaScript and server‑side integrations. Built by elbwalker GmbH in Hamburg, it supports client‑side tagging, consent enforcement, and routing data to any destination such as GA4, Meta Pixel, Snowflake or custom APIs. The platform is MIT‑licensed, runs on any infrastructure, and offers optional managed services and support plans. Documentation, quick‑start guides, and a playground are available online.
layout: provider
modified: '2026-12-24'
name: walkerOS Flow
nav: Providers
network: true
overview: 'walkerOS Flow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tag Management, Open Source, Analytics, and Data Infrastructure.


  walkerOS Flow''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 60.7
    operational_transparency: 4.8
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
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: walkerOS Flow Authentication
  slug: walkeros-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: walkerOS Flow Domain Security
  slug: walkeros-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: walkeros-io
tags:
- Company
- Tag Management
- Open Source
- Analytics
- Data Infrastructure
website: https://walkeros.io/
---
