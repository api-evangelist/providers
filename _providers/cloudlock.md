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
  - '{''url'': ''https://www.cloudlock.com/'', ''status'': 301, ''note'': ''declared website redirects to https://umbrella.cisco.com/products/cloud-access-security-broker-casb — a different registrable domain (cloudlock.com -> cisco.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: company
  title: ''
  type: Website
  url: https://www.cloudlock.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cisco.com/docs/cloud-security/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.umbrella.com/cloudlock-documentation/docs/cisco-cloudlock-apis
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/cloud-security/cloudlock-api-getting-started/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/cloud-security/cloudlock-api-getting-started/
- group: company
  title: ''
  type: Blog
  url: https://www.cloudlock.com/blog/
- group: auth
  href: https://artifacts.apis.io/cloudlock/authentication/cloudlock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudlock-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudlock/conventions/cloudlock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudlock-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudlock/errors/cloudlock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudlock-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/cloudlock/security/cloudlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudlock-domain-security.yml
created: '2026-07-17'
description: CloudLock is a cloud-native Cloud Access Security Broker (CASB) that protects data, users, and applications across SaaS, IaaS, PaaS, and IDaaS environments. Founded in 2011 and acquired by Cisco in 2016, it is now delivered as Cisco Cloudlock within Cisco Umbrella / Cisco Security Cloud. The platform uses an API-driven model to discover sensitive content, detect policy violations, flag anomalous user behavior, and manage cloud application (OAuth) risk. Developers integrate through the Cisco Cloudlock API (v2), a Bearer-token REST API exposing activities, incidents, incident entities, incident aggregates, policies, apps, entities, IP libraries, and anomalies. Originally a portfolio company of Bessemer Venture Partners, CloudLock's developer surface is documented on Cisco DevNet and the Cisco Umbrella documentation hub.
image: https://cdn.umbrella.marketops.umbrella.com/wp-content/uploads/2022/03/22160233/cisco-umbrella-social-share.jpg
layout: provider
modified: '2026-07-18'
name: CloudLock
nav: Providers
network: true
overview: 'CloudLock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Security, CASB, and Cloud Access Security Broker.


  CloudLock''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 6 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 14.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 48.8
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudlock/cloudlock-2026-07-25T205704.png
security:
- kind: authentication
  name: CloudLock Authentication
  slug: cloudlock-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CloudLock Domain Security
  slug: cloudlock-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudlock
tags:
- Company
- Cloud
- Security
- CASB
- Cloud Access Security Broker
- Data Loss Prevention
- Cloud Security
- SaaS Security
- Cisco
website: https://www.cloudlock.com/
---
