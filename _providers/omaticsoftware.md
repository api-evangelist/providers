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
- group: auth
  href: https://artifacts.apis.io/omaticsoftware/well-known/omaticsoftware-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/omaticsoftware-status-security.txt
- group: operate
  title: ''
  type: Support
  url: https://help.omaticsoftware.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.omaticsoftware.com/
- group: agent
  href: https://artifacts.apis.io/omaticsoftware/well-known/omaticsoftware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omaticsoftware-well-known.yml
- group: other
  href: https://artifacts.apis.io/omaticsoftware/hosts/omaticsoftware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omaticsoftware-hosts.yml
- group: other
  href: https://artifacts.apis.io/omaticsoftware/vendors/omaticsoftware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omaticsoftware-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://omaticsoftware.com/terms-condition
- group: operate
  title: ''
  type: StatusPage
  url: https://status.omaticsoftware.com/
- group: auth
  title: ''
  type: Security
  url: https://omaticsoftware.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://omaticsoftware.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://omaticsoftware.com/resources/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OmaticSoftware
- group: auth
  href: https://artifacts.apis.io/omaticsoftware/security/omaticsoftware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/omaticsoftware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/omaticsoftware/security/omaticsoftware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omaticsoftware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omaticsoftware.com/
- group: docs
  title: ''
  type: Documentation
  url: https://omaticsoftware.com/resources/blog/
- group: other
  href: https://artifacts.apis.io/omaticsoftware/privacy/omaticsoftware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/omaticsoftware-privacy-policy.yml
created: '2026-10-21'
description: Omatic Software provides cloud-based integration and data management solutions tailored for nonprofit organizations. Their platform enables seamless data flow between fundraising, donor management, and financial systems, offering features such as data transformation, record matching, deduplication, and bulk cleanup. By centralizing data, Omatic helps nonprofits improve operational efficiency, ensure data accuracy, and support strategic decision‑making across various departments.
image: https://omaticsoftware.com/wp-content/uploads/2026/08/OG.jpg
layout: provider
modified: '2026-10-21'
name: Omatic Software
nav: Providers
network: true
overview: 'Omatic Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Data Integration, Cloud Platform, Automation, and CRM.


  Omatic Software''s developer surface includes support, documentation, and 15 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 19.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omaticsoftware/omaticsoftware-2026-11-03T140640.png
security:
- kind: domain-security
  name: Omatic Software Domain Security
  slug: omaticsoftware-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Omatic Software Trust Center
  slug: omaticsoftware-trust-center
  summary_line: SOC 2, HIPAA
slug: omaticsoftware
tags:
- Non-Profit
- Data Integration
- Cloud Platform
- Automation
- CRM
website: https://omaticsoftware.com/
---
