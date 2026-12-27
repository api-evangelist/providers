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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Pantheon platform REST API (terminus.pantheon.io) underpins the Terminus CLI and enables programmatic management of sites, environments, deployments, domains, backups, teams, organizations, SSH ke
  name: Pantheon REST API
  slug: pantheon-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/pantheon/security/pantheon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pantheon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pantheon/security/pantheon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pantheon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pantheon.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pantheon.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/pantheon-systems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpantheon
- group: company
  title: ''
  type: Blog
  url: https://pantheon.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pantheon.io/plans/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pantheon.io
- group: other
  title: ''
  type: X
  url: https://x.com/getpantheon
- group: commercial
  href: https://artifacts.apis.io/pantheon/plans/pantheon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pantheon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pantheon/rate-limits/pantheon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pantheon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pantheon/finops/pantheon-finops.yml
  title: ''
  type: FinOps
  url: finops/pantheon-finops.yml
- group: other
  href: https://artifacts.apis.io/pantheon/compliance/pantheon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pantheon-compliance.yml
created: '2026-06-13'
description: Pantheon is a WebOps platform for WordPress and Drupal that provides a REST API and CLI (Terminus) for managing sites, environments, deployments, domains, backups, and team workflows. The platform serves over 700,000 sites with built-in dev/staging/production environments, Global CDN, automated updates, and portfolio governance tools.
finops:
- has_sources: false
  method: generated
  name: Pantheon Finops
  primary_unit: ''
  service_category: ''
  slug: pantheon-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pantheon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pantheon.io over HTTP.
  name: Pantheon MCP Server
  slug: pantheon
modified: '2026-06-13'
name: Pantheon
nav: Providers
network: true
overview: 'Pantheon is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Web Ops, WordPress, Drupal, CMS, and Hosting.


  Pantheon''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Pantheon Plans Pricing
  plan_count: 0
  slug: pantheon-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Pantheon Rate Limits
  slug: pantheon-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 24.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 19.0
  previous_composite: 24.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pantheon/pantheon-2026-06-20T191343.png
security:
- kind: domain-security
  name: Pantheon Domain Security
  slug: pantheon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pantheon Trust Center
  slug: pantheon-trust-center
  summary_line: SOC 2, GDPR
slug: pantheon
tags:
- Web Ops
- WordPress
- Drupal
- CMS
- Hosting
- CDN
- DevOps
- Deployment
- Sites
- Environment
website: https://pantheon.io
---
