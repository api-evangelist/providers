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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/fabric-israel/hosts/fabric-israel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabric-israel-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabric-israel/vendors/fabric-israel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabric-israel-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getfabric.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.getfabric.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.getfabric.com/blog/is-warehouse-automation-really-killing-jobs
- group: auth
  href: https://artifacts.apis.io/fabric-israel/security/fabric-israel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fabric-israel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fabric-israel/security/fabric-israel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabric-israel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getfabric.com/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at discovered API host.
  evidence:
  - status: error
    url: https://api.getfabric.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fabric provides automated fulfillment hardware and software solutions for grocery, health‑and‑beauty, and other retailers. Its product suite includes centralized and micro fulfillment centers, nano express units, quick‑pick lockers, and storage‑sortation buffers that support both B2C order fulfillment and B2B store replenishment. The systems are designed to fit a range of footprints and integrate with existing operations.
image: https://cdn.prod.website-files.com/66ebe77f6b0eb144deff3812/676163ed86cf10ab7f62a57c_1200%20(1).jpg
layout: provider
modified: '2026-12-01'
name: Fabric Israel
nav: Providers
network: true
overview: 'Fabric Israel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fulfillment, Automation, Grocery, Health and Beauty, and Micro-Fulfillment.


  Fabric Israel''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fabric Israel Domain Security
  slug: fabric-israel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fabric Israel Vulnerability Disclosure
  slug: fabric-israel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fabric-israel
tags:
- Fulfillment
- Automation
- Grocery
- Health and Beauty
- Micro-Fulfillment
- Robotics
- Q-Commerce
website: https://www.getfabric.com/
---
