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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/sourcedev/security/sourcedev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcedev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.source.dev
- group: company
  title: ''
  type: Blog
  url: https://www.source.dev/journal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sourcedotdev
- group: operate
  title: ''
  type: Support
  url: https://www.source.dev/contact
created: '2026-07-17'
description: Source.dev builds AI-native software tooling that helps device manufacturers develop, build, and update the operating systems that run intelligent devices such as smartphones and electric vehicles. Its platform virtualizes source access (SourceFS) to cut Android checkout-and-build times from hours to minutes, replays build steps across languages and systems for faster CI, and uses LLM-driven merging (Harmony AI / Continuous Merges) to automatically resolve conflicts when applying security patches and OS upgrades to large, long-lived codebases like AOSP. The company is a sales/demo-led platform for device makers and does not currently publish a public developer API, SDK, or self-serve documentation surface.
image: https://cdn.prod.website-files.com/68d10e319cff90a818936956/68f14d0766f36917b069a026_source-og.jpg
layout: provider
modified: '2026-07-21'
name: Source.dev
nav: Providers
network: true
overview: 'Source.dev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Build Systems, Android, and AOSP.


  Source.dev''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.84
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourcedev/sourcedev-2026-09-02T160250.png
security:
- kind: domain-security
  name: Source.dev Domain Security
  slug: sourcedev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sourcedev
tags:
- Company
- Developer Tools
- Build Systems
- Android
- AOSP
- DevOps
- Continuous Integration
- Embedded
- Automotive
- Artificial Intelligence
website: https://www.source.dev
---
