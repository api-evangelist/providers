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
- description: REST API for managing HPE 3PAR StoreServ / Primera / Alletra storage arrays — virtual volumes, CPGs, hosts, ports, VLUNs, snapshots, and remote copy. Served by the WSAPI server that runs on each array
  name: HPE 3PAR Web Services API (WSAPI)
  slug: hpe-3par-web-services-api-wsapi
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/3par/security/3par-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3par-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.hpe.com/blog/
- group: start
  title: HPE 3PAR and Primera Developer Portal
  type: DeveloperPortal
  url: https://developer.hpe.com/platform/hpe-3par-and-primera/home/
- group: docs
  title: HPE 3PAR Web Services API Developer's Guide
  type: Documentation
  url: https://support.hpe.com/hpesc/public/docDisplay?docId=c03606339
- group: docs
  title: WSAPI Operations Reference
  type: APIReference
  url: https://support.hpe.com/hpesc/public/docDisplay?docId=c03606339
- group: build
  title: HPE Storage on GitHub
  type: GitHubOrganization
  url: https://github.com/hpe-storage
- group: operate
  title: HPEDEV Slack Workspace
  type: Support
  url: https://developer.hpe.com/slack-signup/
- group: build
  href: https://artifacts.apis.io/3par/packages/3par-packages.yml
  title: HPE 3PAR client libraries
  type: Packages
  url: packages/3par-packages.yml
- group: build
  href: https://artifacts.apis.io/3par/packages/3par-packages.yml
  title: HPE 3PAR SDKs (Python, Ruby, PowerShell)
  type: SDKs
  url: packages/3par-packages.yml
created: '2026-07-17'
description: 3PAR is an enterprise storage platform, now part of Hewlett Packard Enterprise (HPE acquired 3PAR in 2010), that powers mission-critical applications with HPE 3PAR StoreServ and Primera arrays. For developers and automation engineers, 3PAR exposes the HPE 3PAR Web Services API (WSAPI) — a REST interface that manages storage provisioning, virtual volumes, hosts, ports, CPGs, snapshots, and remote copy on 3PAR/Primera/Alletra arrays, offering a more flexible and programmable alternative to the 3PAR Command Line Interface. HPE publishes first-party client libraries (Python, Ruby, PowerShell) plus Ansible, Puppet, Chef, OpenStack Cinder, and Docker volume integrations against WSAPI. This profile was surfaced as a venture-portfolio lead (Mayfield, Menlo Ventures backed the original 3PAR before its IPO and HP acquisition) and enriched from HPE's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/3par.png
layout: provider
modified: '2026-10-06'
name: 3PAR (HPE 3PAR StoreServ)
nav: Providers
network: true
overview: '3PAR (HPE 3PAR StoreServ) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Enterprise Storage, Infrastructure, and Data Management.


  3PAR (HPE 3PAR StoreServ)''s developer surface includes engineering blog, documentation, API reference, support, and 5 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.2
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3par/3par-2026-07-25T181153.png
security:
- kind: domain-security
  name: 3PAR (HPE 3PAR StoreServ) Domain Security
  slug: 3par-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 3par
tags:
- Company
- Storage
- Enterprise Storage
- Infrastructure
- Data Management
- REST API
- WSAPI
- HPE
website: https://developer.hpe.com/platform/hpe-3par-and-primera/home/
---
