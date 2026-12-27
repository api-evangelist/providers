---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://ermetic.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.tenable.com/solutions/cloud-security — a different registrable domain (ermetic.com -> tenable.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/ermetic/security/ermetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ermetic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ermetic.com/
- group: docs
  title: Ermetic / Tenable Cloud Security API docs (login required)
  type: APIReference
  url: https://us.app.ermetic.com/docs/api/index
- group: company
  title: ''
  type: Blog
  url: https://ermetic.com/blog/
created: '2026-07-17'
description: Ermetic is a cloud security company founded in 2019 that pioneered cloud infrastructure entitlement management (CIEM) as part of a unified, identity-first cloud-native application protection platform (CNAPP) spanning AWS, Azure, and GCP. The platform provides full visibility into permissions and entitlements across multi-cloud environments, least-privilege and just-in-time access controls, anomaly detection against behavioral baselines, and compliance and cloud security posture management (CSPM). Ermetic raised roughly $100M from investors including Accel, Norwest Venture Partners, Glilot Capital Partners, and Target Global, and was acquired by Tenable in October 2023 for approximately $265M. The product now ships as Tenable Cloud Security; the ermetic.com domain redirects to Tenable, and the former Ermetic customer application (us.app.ermetic.com) exposes a login-gated REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ermetic.png
layout: provider
modified: '2026-07-19'
name: Ermetic
nav: Providers
network: true
overview: 'Ermetic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, CIEM, and CNAPP.


  Ermetic''s developer surface includes API reference, engineering blog, and 2 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.62
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/ermetic/ermetic-2026-07-25T213610.png
security:
- kind: domain-security
  name: Ermetic Domain Security
  slug: ermetic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ermetic
tags:
- Company
- Security
- Cloud Security
- CIEM
- CNAPP
- Identity
- Entitlements
- Multi-Cloud
website: https://ermetic.com/
---
