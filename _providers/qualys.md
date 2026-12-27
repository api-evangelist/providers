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
api_count: 2
apis:
- description: 'REST/XML API for managing the full Vulnerability Management Detection and Response lifecycle including asset inventory, scans, vulnerability findings, prioritization, and reports. Base URL varies per '
  name: Qualys VMDR API
  slug: vmdr-api
- description: Authentication endpoint that issues JSON Web Tokens (JWT) used as Bearer credentials for newer Qualys APIs (VMDR OT, CSAM, TotalCloud). Clients post username and password to /auth and pass the returne
  name: Qualys Authentication API
  slug: authentication-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/qualys/security/qualys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualys-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qualys
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualys
- group: company
  title: ''
  type: Website
  url: https://www.qualys.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qualys.com
- group: other
  title: ''
  type: API Framework
  url: https://docs.qualys.com/en/vmdr-mobile/api/get_started/qualys_api_framework.htm
- group: start
  title: ''
  type: Free Trial
  url: https://www.qualys.com/free-trial/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qualys.com/forms/contact-us/
- group: operate
  title: ''
  type: Community
  url: https://success.qualys.com/discussions/s/
- group: operate
  title: ''
  type: Support
  url: https://www.qualys.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qualys.com
- group: company
  title: ''
  type: Blog
  url: https://blog.qualys.com/feed
created: '2026-05-11'
description: Qualys is a cloud-based security and compliance platform offering Vulnerability Management Detection and Response (VMDR), Policy Compliance, Web Application Scanning, Container Security, EDR, and Cloud Security Posture Management. The Qualys API framework exposes XML and JSON REST endpoints across platform pods (qualysapi.qualys.com, qualysapi.qg2.apps.qualys.com, etc.) for managing scans, assets, vulnerabilities, reports, and findings. Authentication supports HTTP Basic auth and JWT bearer tokens via the Qualys Authentication API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qualys.png
layout: provider
modified: '2026-05-11'
name: Qualys
nav: Providers
network: true
overview: 'Qualys is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Vulnerability Management, Compliance, VMDR, and Cloud Security.


  Qualys'' developer surface includes documentation, pricing, support, engineering blog, and 8 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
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
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 11.4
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
screenshot: https://apis.io/screenshots/qualys/qualys-2026-06-20T192405.png
security:
- kind: domain-security
  name: Qualys Domain Security
  slug: qualys-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qualys
tags:
- Security
- Vulnerability Management
- Compliance
- VMDR
- Cloud Security
- Web Application Scanning
website: https://www.qualys.com
---
