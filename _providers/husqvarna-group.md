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
- description: Developer portal for Husqvarna Group offering APIs and integration information.
  name: Husqvarna Developer Portal
  slug: husqvarna-developer-portal
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/husqvarna-group/hosts/husqvarna-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/husqvarna-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/husqvarna-group/vendors/husqvarna-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/husqvarna-group-vendors.yml
- group: build
  href: https://artifacts.apis.io/husqvarna-group/packages/husqvarna-group-packages.yml
  title: ''
  type: SDKs
  url: packages/husqvarna-group-packages.yml
- group: build
  href: https://artifacts.apis.io/husqvarna-group/packages/husqvarna-group-packages.yml
  title: ''
  type: Packages
  url: packages/husqvarna-group-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.husqvarnagroup.com/en/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacyportal.husqvarnagroup.com/en/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.husqvarnagroup.com/en/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.husqvarnagroup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/husqvarnagroup
- group: auth
  href: https://artifacts.apis.io/husqvarna-group/security/husqvarna-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/husqvarna-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://husqvarnagroup.com/
- group: commercial
  href: https://artifacts.apis.io/husqvarna-group/terms/husqvarna-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/husqvarna-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/husqvarna-group/privacy/husqvarna-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/husqvarna-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/husqvarna-group/eligibility/husqvarna-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/husqvarna-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/husqvarna-group/data-license/husqvarna-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/husqvarna-group-data-license.yml
coverage:
  checked: '2026-10-15'
  detail: Developer portal pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://portal.husqvarnagroup.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Husqvarna Group is a global leader in outdoor power products, including chainsaws, lawn mowers, and garden tools, as well as professional forestry equipment. The company operates through several divisions such as Husqvarna Forest & Garden, Gardena, and Husqvarna Construction, serving both consumer and professional markets worldwide. It focuses on innovation, sustainability, and digital services, offering connected devices and platforms for efficient outdoor work.
image: https://www.husqvarnagroup.com/sites/husqvarna/files/styles/open_graph/public/media/JH-648487-1920x720.jpg?itok=WjPxVg9-
layout: provider
modified: '2026-10-14'
name: Husqvarna Group
nav: Providers
network: true
overview: Husqvarna Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Outdoor, PowerTools, Forestry, and Sustainability.
random_paper: 27
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/husqvarna-group/husqvarna-group-2026-11-03T133549.png
security:
- kind: domain-security
  name: Husqvarna Group Domain Security
  slug: husqvarna-group-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: husqvarna-group
tags:
- Company
- Outdoor
- PowerTools
- Forestry
- Sustainability
website: https://husqvarnagroup.com/
---
