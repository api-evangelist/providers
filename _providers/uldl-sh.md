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
- group: other
  href: https://artifacts.apis.io/uldl-sh/hosts/uldl-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uldl-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/uldl-sh/vendors/uldl-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uldl-sh-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thedanielforum
- group: auth
  href: https://artifacts.apis.io/uldl-sh/security/uldl-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uldl-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uldl.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://uldl.sh/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uldl.sh/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uldl.sh/terms-of-service
- group: company
  title: ''
  type: About
  url: https://uldl.sh/about
coverage:
  checked: '2026-11-27'
  detail: Documentation is served as a JavaScript‑rendered HTML page with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://uldl.sh/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: uldl.sh provides a simple command‑line file sharing service that lets agents and developers upload, download, and version text or binary files directly from the terminal using curl or MCP tools. It offers free storage of 250 MB with a 4.5 MB per‑file limit, unlimited public blobs, and optional private visibility. Pricing tiers include a free tier and a $5 / month Pro plan with 10 GB storage and higher limits. The service is optimized for automation, integrates with MCP servers, and includes rate‑limited API access for agents.
image: https://uldl.sh/opengraph-image?9aa4fab55ca1befe
layout: provider
modified: '2026-11-27'
name: uldl.sh
nav: Providers
network: true
overview: 'uldl.sh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include File Sharing, Command Line, Open Source, and Cloud.


  uldl.sh''s developer surface includes documentation and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uldl.sh Domain Security
  slug: uldl-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uldl-sh
tags:
- File Sharing
- Command Line
- Open Source
- Cloud
website: https://uldl.sh/
---
