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
    auth_clarity: bearer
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for building and managing cloud applications via Cosmiccloud platform.
  name: Cosmiccloud API
  slug: cosmiccloud-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cosmiccloud/authentication/cosmiccloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cosmiccloud-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cosmiccloud/llms/cosmiccloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosmiccloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/cosmiccloud/well-known/cosmiccloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cosmiccloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/cosmiccloud/hosts/cosmiccloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cosmiccloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/cosmiccloud/vendors/cosmiccloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cosmiccloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cosmocloud.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cosmocloud.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cosmocloud.io/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cosmocloud.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cosmocloud
- group: auth
  href: https://artifacts.apis.io/cosmiccloud/security/cosmiccloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmiccloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosmocloud.io
coverage:
  detail: Documentation pages are served as JavaScript‑rendered single‑page apps, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.cosmocloud.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-11'
description: Cosmiccloud provides an auto‑DevOps platform that enables developers to deploy, scale, and monitor applications across multiple cloud providers with minimal effort. Their solution offers a no‑code backend, automated release and rollback, logging, DNS integration, and comprehensive monitoring, targeting startups and small‑scale companies seeking to reduce operational overhead and accelerate delivery.
image: https://cosmocloud.io/opengraph-image.png?a133d11a1c5c7b13
layout: provider
modified: '2026-10-11'
name: Cosmiccloud
nav: Providers
network: true
overview: 'Cosmiccloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, DevOps, Automation, Deployment, and Startups.


  Cosmiccloud''s developer surface includes authentication, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 16.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosmiccloud/cosmiccloud-2026-11-03T125420.png
security:
- kind: authentication
  name: Cosmiccloud Authentication
  slug: cosmiccloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cosmiccloud Domain Security
  slug: cosmiccloud-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cosmiccloud
tags:
- Cloud
- DevOps
- Automation
- Deployment
- Startups
- Company
website: https://cosmocloud.io
---
