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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: 'ProgrammableWeb maintained the world''s largest directory of open web APIs, mashups, and developer tools. The directory documented over 19,000 APIs and served as the primary resource for API discovery '
  name: ProgrammableWeb API Directory
  slug: programmableweb-directory
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/programmableweb/plans/programmableweb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/programmableweb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/programmableweb/rate-limits/programmableweb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/programmableweb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/programmableweb/finops/programmableweb-finops.yml
  title: ''
  type: FinOps
  url: finops/programmableweb-finops.yml
- group: other
  title: Alcatel-Lucent
  type: ParentCompany
  url: https://apis.io/providers/alcatel-lucent/
- group: auth
  href: https://artifacts.apis.io/programmableweb/security/programmableweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/programmableweb-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/programmableweb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/programmableweb
- group: company
  title: ''
  type: Website
  url: https://www.programmableweb.com
- group: other
  title: ''
  type: Retirement Notice
  url: https://www.mulesoft.com/programmableweb
- group: other
  title: ''
  type: Internet Archive
  url: https://web.archive.org/web/2022/https://www.programmableweb.com
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/ProgrammableWeb
- group: other
  title: ''
  type: Article
  url: https://apievangelist.com/2022/10/15/programmableweb-is-shutting-down/
- group: other
  title: ''
  type: History
  url: https://apievangelist.com/2012/12/30/history-of-apis-programmableweb/
created: '2026-03-26'
description: ProgrammableWeb was the original API directory and developer resource, founded by John Musser in 2005, documenting over 19,000 open web APIs and thousands of mashups and applications over 17 years of operation. It was acquired by Alcatel-Lucent in 2010, sold to MuleSoft in 2013, and ultimately shut down in October 2022 following Salesforce's acquisition of MuleSoft. The site's content is preserved through the Internet Archive's Wayback Machine.
finops:
- has_sources: false
  method: generated
  name: ProgrammableWeb Finops
  primary_unit: request
  service_category: API
  slug: programmableweb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/programmableweb.png
layout: provider
modified: '2026-04-28'
name: ProgrammableWeb
nav: Providers
network: true
overview: ProgrammableWeb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Aggregation, API Directory, API Discovery, Archived, and Developer Resources.
plans:
- name: ProgrammableWeb Plans Pricing
  plan_count: 3
  slug: programmableweb-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: ProgrammableWeb Rate Limits
  slug: programmableweb-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/programmableweb/programmableweb-2026-06-20T192145.png
security:
- kind: domain-security
  name: ProgrammableWeb Domain Security
  slug: programmableweb-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: programmableweb
tags:
- API Aggregation
- API Directory
- API Discovery
- Archived
- Developer Resources
- Mashups
- Defunct
website: https://www.programmableweb.com
---
