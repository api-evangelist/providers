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
api_count: 1
apis:
- description: API for FollowUpThen email reminder service, documented at the Help Center.
  name: FollowUpThen API
  slug: followupthen-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/followupthen/hosts/followupthen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/followupthen-hosts.yml
- group: other
  href: https://artifacts.apis.io/followupthen/vendors/followupthen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/followupthen-vendors.yml
- group: build
  href: https://artifacts.apis.io/followupthen/packages/followupthen-packages.yml
  title: ''
  type: SDKs
  url: packages/followupthen-packages.yml
- group: build
  href: https://artifacts.apis.io/followupthen/packages/followupthen-packages.yml
  title: ''
  type: Packages
  url: packages/followupthen-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.followupthen.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.followupthen.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.followupthen.com/article-categories/getting-started-with-followupthen/
- group: docs
  title: ''
  type: Documentation
  url: https://help.followupthen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/followupthen
- group: auth
  href: https://artifacts.apis.io/followupthen/security/followupthen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/followupthen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.followupthen.com/
coverage:
  checked: '2026-12-16'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 503
    url: https://api.followupthen.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FollowUpThen provides a simple, free email reminder service that helps users keep track of follow‑ups and important communications. The platform lets you schedule reminder emails, manage contacts, and automate follow‑up sequences without needing complex CRM tools. It targets individuals and small teams looking to improve productivity and ensure no conversation falls through the cracks. The service is web‑based, with a clean interface and integrates with common email providers, offering a straightforward way to stay on top of outreach and personal follow‑ups.
layout: provider
modified: '2026-12-16'
name: FollowUpThen
nav: Providers
network: true
overview: 'FollowUpThen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Reminder, Productivity, and Software-as-a-Service.


  FollowUpThen''s developer surface includes getting-started guide, documentation, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 14.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FollowUpThen Domain Security
  slug: followupthen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: followupthen
tags:
- Company
- Email
- Reminder
- Productivity
- Software-as-a-Service
website: https://www.followupthen.com/
---
