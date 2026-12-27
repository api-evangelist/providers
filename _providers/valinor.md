---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: auth
  href: https://artifacts.apis.io/valinor/security/valinor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valinor-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.valinor.co
- group: company
  title: About
  type: About
  url: https://www.valinor.co/about
- group: other
  title: Products
  type: Products
  url: https://www.valinor.co/products
- group: company
  title: Blog
  type: Blog
  url: https://www.valinor.co/newsroom
- group: company
  title: Careers
  type: Careers
  url: https://www.valinor.co/careers
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/valinor-enterprises
- group: build
  href: https://artifacts.apis.io/valinor/packages/valinor-packages.yml
  title: Packages
  type: Packages
  url: packages/valinor-packages.yml
- group: agent
  href: https://artifacts.apis.io/valinor/llms/valinor-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/valinor-llms.txt
created: '2026-07-17'
description: Valinor Enterprises is a defense and government technology operational holding company — a "company of companies" that builds and buys mission-critical technologies to fill the gaps others ignore. It centralizes go-to-market, compliance, security, and operations while decentralizing engineering across lean Product Companies including Condor (attritable aerial systems), Dispatch (drone charging infrastructure, selected by DIU for the CADDS program), Harbor (expeditionary medical systems for the Marine Corps), Reflex (smart optics with onboard vision models), and Streamline (AI-enabled data collection with structured ontology write-back). Backed by General Catalyst; raised a $54M Series A led by Friends & Family Capital. Valinor publishes no public API or developer portal; its developer footprint is a GitHub organization and the @valinor-enterprises npm scope.
image: https://cdn.sanity.io/images/gjo13ait/production/c14c2b6b74056e1dac60360b5491582f50cd710e-1200x630.jpg
layout: provider
modified: '2026-07-21'
name: Valinor
nav: Providers
network: true
overview: 'Valinor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Government, Drones, and Military Technology.


  Valinor''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.96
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valinor/valinor-2026-09-02T165325.png
security:
- kind: domain-security
  name: Valinor Domain Security
  slug: valinor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valinor
tags:
- Company
- Defense
- Government
- Drones
- Military Technology
- IoT
- Data Collection
- Hardware
website: https://www.valinor.co
---
