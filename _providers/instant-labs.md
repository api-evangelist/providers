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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/instant-labs/well-known/instant-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instant-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/instant-labs/hosts/instant-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/instant-labs-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instant.ai/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instant.ai/policies/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instant-labs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://instant.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://instant.ai/blog
- group: auth
  href: https://artifacts.apis.io/instant-labs/security/instant-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instant-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instant.ca
coverage:
  checked: '2026-12-23'
  detail: Developer reference page https://instant.ai/mcp returns HTML without a machine-readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://instant.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Instant Labs provides at‑cost domain registration, a website builder, built‑in analytics, and a public MCP & API for developers. Users can search, register, and manage domains instantly, build sites in minutes, and access tools like background removal and image compression. The platform emphasizes privacy, no‑markup pricing, and free WHOIS privacy, targeting developers and small businesses seeking quick, affordable web presence.
image: https://instant.ai/instant-ai-opengraph.png
layout: provider
modified: '2026-12-17'
name: Instant Labs
nav: Providers
network: true
overview: 'Instant Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registration, Website Builder, Analytics, Privacy, and Coding Agents.


  Instant Labs'' developer surface includes changelog, engineering blog, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.8
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Instant Labs Domain Security
  slug: instant-labs-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: instant-labs
tags:
- Domain Registration
- Website Builder
- Analytics
- Privacy
- Coding Agents
website: https://instant.ca
---
