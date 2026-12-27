---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://commandbar.com/'', ''status'': 301, ''note'': ''declared website redirects to https://amplitude.com/guides-and-surveys — a different registrable domain (commandbar.com -> amplitude.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: Amplitude
  type: ParentCompany
  url: https://apis.io/providers/amplitude/
- group: company
  title: ''
  type: Website
  url: https://commandbar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://amplitude.com/guides-and-surveys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commandbar
- group: build
  href: https://artifacts.apis.io/commandbar/packages/commandbar-packages.yml
  title: ''
  type: Packages
  url: packages/commandbar-packages.yml
- group: build
  href: https://artifacts.apis.io/commandbar/packages/commandbar-packages.yml
  title: ''
  type: SDKs
  url: packages/commandbar-packages.yml
- group: design
  href: https://artifacts.apis.io/commandbar/lifecycle/commandbar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commandbar-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/commandbar/security/commandbar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commandbar-domain-security.yml
created: '2026-07-17'
description: CommandBar is a product-adoption and in-app user-assistance platform that helps SaaS teams onboard, guide, and support users directly inside their web applications. Its embeddable widget bundles a command palette / universal search (Spotlight), an AI copilot, contextual help (HelpHub), nudges and product tours, checklists, and in-app surveys, all driven by a JavaScript SDK (npm `commandbar`) that boots against an organization ID. CommandBar was founded in 2020, backed by Insight Partners among others, and acquired by Amplitude in 2024; the product is now delivered as Amplitude Guides & Surveys. The standalone commandbar.com developer surface (SDK reference, REST API, changelog) has been retired and redirects to Amplitude, though the npm SDK remains published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/commandbar.png
layout: provider
modified: '2026-07-18'
name: commandbar
nav: Providers
network: true
overview: 'commandbar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Adoption, User Onboarding, In-App Support, and Digital Adoption.


  commandbar''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commandbar/commandbar-2026-07-25T210126.png
security:
- kind: domain-security
  name: commandbar Domain Security
  slug: commandbar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commandbar
tags:
- Company
- Product Adoption
- User Onboarding
- In-App Support
- Digital Adoption
- Customer Experience
- Software-as-a-Service
website: https://commandbar.com/
---
