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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LumApps digital workplace platform
  name: LumApps API
  slug: lumapps-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lumapps/llms/lumapps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumapps-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumapps/well-known/lumapps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumapps-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumapps/hosts/lumapps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumapps-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumapps/vendors/lumapps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumapps-vendors.yml
- group: build
  href: https://artifacts.apis.io/lumapps/packages/lumapps-packages.yml
  title: ''
  type: SDKs
  url: packages/lumapps-packages.yml
- group: build
  href: https://artifacts.apis.io/lumapps/packages/lumapps-packages.yml
  title: ''
  type: Packages
  url: packages/lumapps-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.lumapps.com/legal/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://support.lumapps.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.lumapps.com/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumapps.com/de/insights/blog/datenschutzgesetz-schweiz-2023
- group: company
  title: ''
  type: Newsroom
  url: https://www.lumapps.com/insights/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.lumapps.com/index.html
- group: company
  title: ''
  type: Blog
  url: https://www.lumapps.com/insights/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lumapps.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumapps
- group: auth
  href: https://artifacts.apis.io/lumapps/security/lumapps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumapps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumapps.com/
- group: company
  title: ''
  type: Website
  url: https://www.lumapps.com/beekeeper
coverage:
  checked: '2026-12-15'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://developer.lumapps.com/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: LumApps provides a digital workplace platform that integrates intranet, collaboration, and content management tools for enterprises. It enables employees to access internal sites, share knowledge, and engage with company resources through a unified interface, enhancing communication and productivity across organizations.
image: https://cdn.prod.website-files.com/694159454607d4764c350591/69fe23378fd2a278ff8ec690_product_overallvisual_en.webp
layout: provider
modified: '2026-12-15'
name: LumApps
nav: Providers
network: true
overview: 'LumApps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Workplace, Collaboration, Enterprise, and Intranet.


  LumApps'' developer surface includes support, engineering blog, documentation, and 15 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 19.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 14.3
  previous_composite: 20.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LumApps Domain Security
  slug: lumapps-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lumapps
tags:
- Company
- Digital Workplace
- Collaboration
- Enterprise
- Intranet
- Communications
- Employee Engagement
- Frontline
- Software-as-a-Service
website: https://www.lumapps.com/
---
