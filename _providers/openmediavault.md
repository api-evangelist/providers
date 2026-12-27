---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/openmediavault/changelog/openmediavault-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openmediavault-changelog.yml
- group: operate
  href: https://artifacts.apis.io/openmediavault/lifecycle/openmediavault-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/openmediavault-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openmediavault/lifecycle/openmediavault-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openmediavault-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/openmediavault/hosts/openmediavault-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmediavault-hosts.yml
- group: other
  href: https://artifacts.apis.io/openmediavault/vendors/openmediavault-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openmediavault-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openmediavault/security/openmediavault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmediavault-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openmediavault.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openmediavault.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openmediavault.org/install.html
- group: operate
  title: ''
  type: Support
  url: https://forum.openmediavault.org
- group: company
  title: ''
  type: Blog
  url: https://www.openmediavault.org/blog.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openmediavault
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openmediavault.org/imprint.html
- group: commercial
  href: https://artifacts.apis.io/openmediavault/terms/openmediavault-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openmediavault-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/openmediavault/data-license/openmediavault-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openmediavault-data-license.yml
created: '2026-10-28'
description: OpenMediaVault provides a free, open‑source network attached storage (NAS) solution built on Debian Linux, enabling individuals and small businesses to store, share, and back up data on their own hardware. It offers a web‑based admin interface, extensible plugins, and features such as S.M.A.R.T., snapshots, and remote access, emphasizing data sovereignty and ease of use without requiring deep technical expertise.
image: https://www.openmediavault.org/favicon.ico
layout: provider
modified: '2026-10-28'
name: openmediavault
nav: Providers
network: true
overview: 'openmediavault is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NAS, Open Source, Data Sovereignty, and Linux.


  openmediavault''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 0
  name: openmediavault Rate Limits
  slug: openmediavault-rate-limits
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openmediavault/openmediavault-2026-11-03T140648.png
security:
- kind: authentication
  name: openmediavault Authentication
  slug: openmediavault-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: openmediavault Domain Security
  slug: openmediavault-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openmediavault
tags:
- Company
- NAS
- Open Source
- Data Sovereignty
- Linux
website: https://www.openmediavault.org/
---
