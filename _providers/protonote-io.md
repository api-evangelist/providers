---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/protonote-io/plans/protonote-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protonote-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/protonote-io/llms/protonote-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protonote-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/protonote-io/well-known/protonote-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protonote-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/protonote-io/hosts/protonote-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protonote-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/protonote-io/vendors/protonote-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protonote-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/protonote-io/security/protonote-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protonote-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protonote.io/
- group: docs
  title: ''
  type: Documentation
  url: https://protonote.io/connector
- group: commercial
  title: ''
  type: Pricing
  url: https://protonote.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protonote.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protonote.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://protonote.io/login
coverage:
  checked: '2026-11-22'
  detail: GraphQL and MCP endpoints return 401, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://protonote.io/api/graphql
  - status: 401
    url: https://protonote.io/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: ProtoNote provides a collaborative platform for sharing AI‑generated prototypes, designs, and files. Users can upload various file types, add notes, and collect feedback directly on shared links. The service emphasizes privacy, offering free private sharing by default and optional paid plans for advanced features like unlimited prototypes, version history, and team collaboration. It integrates with Claude AI for seamless prototype generation and supports easy sharing via links without requiring recipient accounts.
image: https://protonote.io/og.png
layout: provider
modified: '2026-11-22'
name: ProtoNote
nav: Providers
network: true
overview: 'ProtoNote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Artificial Intelligence, Prototyping, File Sharing, and Privacy.


  ProtoNote''s developer surface includes documentation, pricing, signup flow, and 9 more developer resources.'
plans:
- name: ProtoNote Plans Pricing
  plan_count: 2
  slug: protonote-io-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProtoNote Domain Security
  slug: protonote-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: protonote-io
tags:
- Collaboration
- Artificial Intelligence
- Prototyping
- File Sharing
- Privacy
website: https://protonote.io/
---
