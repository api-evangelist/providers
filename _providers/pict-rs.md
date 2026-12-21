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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Simple image hosting service API as described in the repository README.
  name: pict-rs API
  slug: pict-rs-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/pict-rs/changelog/pict-rs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pict-rs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/pict-rs/well-known/pict-rs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pict-rs-well-known.yml
- group: other
  href: https://artifacts.apis.io/pict-rs/hosts/pict-rs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pict-rs-hosts.yml
- group: build
  href: https://artifacts.apis.io/pict-rs/packages/pict-rs-packages.yml
  title: ''
  type: SDKs
  url: packages/pict-rs-packages.yml
- group: build
  href: https://artifacts.apis.io/pict-rs/packages/pict-rs-packages.yml
  title: ''
  type: Packages
  url: packages/pict-rs-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://git.asonix.dog/asonix/pict-rs/releases
- group: auth
  href: https://artifacts.apis.io/pict-rs/security/pict-rs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pict-rs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://git.asonix.dog/asonix/pict-rs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://git.asonix.dog/asonix/pict-rs
- group: docs
  title: ''
  type: Documentation
  url: https://git.asonix.dog/asonix/pict-rs/raw/branch/main/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://git.asonix.dog/asonix/pict-rs/raw/branch/main/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://git.asonix.dog/asonix/pict-rs/raw/branch/main/README.md
- group: operate
  title: ''
  type: Support
  url: https://matrix.to/#/#pictrs:matrix.asonix.dog?via=matrix.asonix.dog
- group: company
  title: ''
  type: Blog
  url: https://masto.asonix.dog/@asonix
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masto.asonix.dog/privacy-policy
coverage:
  checked: '2026-10-28'
  detail: API endpoints require an X-Api-Token header, and the documentation does not provide a public contract.
  evidence:
  - status: 200
    url: https://git.asonix.dog/asonix/pict-rs/raw/branch/main/README.md
  reason: partner-login
  state: gated
created: '2026-10-28'
description: pict-rs is an open-source, self-hosted image hosting service written in Rust. It provides a simple HTTP API for uploading, retrieving, and managing images, supporting features such as animated GIFs, video files, and configurable storage back‑ends. The project is maintained by the developer known as asonix and is hosted on a Forgejo instance, with documentation available in the repository README and a community chat on Matrix. It is licensed under AGPL‑3.0 and can be run via command‑line, Docker, or as a system service.
image: https://git.asonix.dog/asonix/pict-rs/-/summary-card
layout: provider
modified: '2026-10-28'
name: pict-rs
nav: Providers
network: true
overview: 'pict-rs publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Image Hosting, Rust, Open Source, and Self-Hosted.


  The pict-rs catalog on APIs.io includes 1 Spectral governance ruleset.


  pict-rs'' developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
plans:
- name: pict-rs Plans Pricing
  plan_count: 0
  slug: pict-rs-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: pict-rs Rate Limits
  slug: pict-rs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: pict-rs API Rules
  rule_count: 34
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 10
  slug: pict-rs-rules
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 16.2
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/pict-rs/pict-rs-2026-11-03T141207.png
security:
- kind: authentication
  name: pict-rs Authentication
  slug: pict-rs-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: pict-rs Domain Security
  slug: pict-rs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: pict-rs Vulnerability Disclosure
  slug: pict-rs-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-actions-run
  slug: pict-rs-get-actions-run
slug: pict-rs
tags:
- Image Hosting
- Rust
- Open Source
- Self-Hosted
website: https://git.asonix.dog/asonix/pict-rs
---
