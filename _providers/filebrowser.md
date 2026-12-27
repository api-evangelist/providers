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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/filebrowser/plans/filebrowser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filebrowser-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/filebrowser/hosts/filebrowser-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filebrowser-hosts.yml
- group: other
  href: https://artifacts.apis.io/filebrowser/vendors/filebrowser-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filebrowser-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.github.com
- group: start
  title: ''
  type: SignUp
  url: https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E&source=header-repo&source_repo=filebrowser%2Ffilebrowser
- group: auth
  title: ''
  type: Security
  url: https://github.com/filebrowser/filebrowser/security
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/why-github
- group: auth
  href: https://artifacts.apis.io/filebrowser/security/filebrowser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filebrowser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/filebrowser/filebrowser
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/filebrowser/filebrowser/tree/master/docs
coverage:
  checked: '2026-10-28'
  detail: No public API documentation or machine‑readable contract was found for File Browser.
  evidence:
  - status: 200
    url: https://filebrowser.org/
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: File Browser is an open‑source web file manager that provides a self‑hosted interface for browsing, uploading, downloading, editing and sharing files within a specified directory. It supports authentication, permissions, and a range of configuration options, and can be deployed as a single binary or Docker container. The project is archived as of September 2026, with no further releases or security updates planned, so users should consider alternatives for production use.
image: https://opengraph.githubassets.com/e430d0b32ca242ae4005de8cadae205a5645e6f6278ae9ed8956787c7b1dc67b/filebrowser/filebrowser
layout: provider
modified: '2026-10-28'
name: File Browser
nav: Providers
network: true
overview: 'File Browser is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include File Management, Open Source, Self-Hosted, Archived, and Go.


  File Browser''s developer surface includes support, signup flow, pricing, documentation, and 7 more developer resources.'
plans:
- name: File Browser Plans Pricing
  plan_count: 3
  slug: filebrowser-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 19.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/filebrowser/filebrowser-2026-11-03T132008.png
security:
- kind: domain-security
  name: File Browser Domain Security
  slug: filebrowser-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: filebrowser
tags:
- File Management
- Open Source
- Self-Hosted
- Archived
- Go
---
