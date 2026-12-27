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
- description: Integration platform APIs for Microsoft Dynamics 365, SharePoint, Exchange, Google Drive, and other enterprise applications.
  name: Connecting Software API
  slug: connecting-software-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/connecting-software/llms/connecting-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connecting-software-llms.txt
- group: other
  href: https://artifacts.apis.io/connecting-software/hosts/connecting-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/connecting-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/connecting-software/vendors/connecting-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/connecting-software-vendors.yml
- group: auth
  href: https://artifacts.apis.io/connecting-software/security/connecting-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connecting-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connecting-software.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.connecting-software.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.connecting-software.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.connecting-software.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.connecting-software.com/
- group: operate
  title: ''
  type: Support
  url: https://www.connecting-software.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.connecting-software.com/blog/
coverage:
  checked: '2026-10-19'
  detail: OpenAPI endpoint returns a login page requiring authentication, blocking contract discovery.
  evidence:
  - status: 200
    url: https://dev.connecting-software.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-19'
description: Connecting Software provides integration platforms and products that enable seamless data synchronization between Microsoft Dynamics 365, SharePoint, Exchange, Google Drive, and other enterprise applications. Their solutions cover document management, synchronization, access control, and migration, targeting both small businesses and large enterprises seeking to automate and streamline data flows across cloud and on‑premises systems. The company emphasizes secure, mission‑critical integration with a focus on compliance and scalability.
image: https://www.connecting-software.com/wp-content/uploads/2025/11/cropped-Feature-Image-Homepage.jpg
layout: provider
modified: '2026-10-19'
name: Connecting Software
nav: Providers
network: true
overview: 'Connecting Software is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Data Synchronization, Microsoft Dynamics, and SharePoint.


  Connecting Software''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connecting-software/connecting-software-2026-11-03T125120.png
security:
- kind: domain-security
  name: Connecting Software Domain Security
  slug: connecting-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: connecting-software
tags:
- Company
- Integration
- Data Synchronization
- Microsoft Dynamics
- SharePoint
website: https://www.connecting-software.com/
---
