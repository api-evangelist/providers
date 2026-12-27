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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.zmanda.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zmanda.com/blog/feed/
- group: auth
  href: https://artifacts.apis.io/zmanda/security/zmanda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zmanda-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zmanda/security/zmanda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zmanda-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zmanda.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.zmanda.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.zmanda.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zmanda
- group: start
  title: ''
  type: Login
  url: https://network.zmanda.com/
- group: other
  href: https://artifacts.apis.io/zmanda/compliance/zmanda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zmanda-compliance.yml
created: '2026-07-17'
description: Zmanda is an enterprise backup and recovery software provider and the commercial steward of the open-source Amanda (Advanced Maryland Automatic Network Disk Archiver) project. Its products protect Linux, Windows and macOS systems, databases, and application data with agent-based and agentless backups that write to local disk, tape, and public-cloud object storage. The company maintains an active GitHub organization (github.com/zmanda) around the Amanda backup engine and related tooling, operates a customer-facing management portal at the Zmanda Network (network.zmanda.com), and publishes API documentation for programmatic backup and recovery management at api.zmanda.com. Zmanda was an early portfolio company of Canaan Partners.
image: https://14528274.fs1.hubspotusercontent-na1.net/hub/14528274/hubfs/Logos/Zmanda%20Logo%202022.png
layout: provider
modified: '2026-10-06'
name: Zmanda
nav: Providers
network: true
overview: 'Zmanda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backup, Recovery, Data Protection, and Disaster Recovery.


  Zmanda''s developer surface includes engineering blog, API reference, documentation, and 7 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zmanda/zmanda-2026-09-02T171819.png
security:
- kind: domain-security
  name: Zmanda Domain Security
  slug: zmanda-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zmanda Trust Center
  slug: zmanda-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR, CCPA
slug: zmanda
tags:
- Company
- Backup
- Recovery
- Data Protection
- Disaster Recovery
- Cloud Backup
- Storage
- Enterprise Software
- Amanda
- Database Backup
website: https://www.zmanda.com/
---
