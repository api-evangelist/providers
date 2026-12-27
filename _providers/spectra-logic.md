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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/spectra-logic/llms/spectra-logic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spectra-logic-llms.txt
- group: agent
  href: https://artifacts.apis.io/spectra-logic/well-known/spectra-logic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spectra-logic-well-known.yml
- group: other
  href: https://artifacts.apis.io/spectra-logic/hosts/spectra-logic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spectra-logic-hosts.yml
- group: other
  href: https://artifacts.apis.io/spectra-logic/vendors/spectra-logic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spectra-logic-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://spectralogic.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpectraLogic
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spectralogic.com/
- group: auth
  href: https://artifacts.apis.io/spectra-logic/security/spectra-logic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectra-logic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spectralogic.com/
- group: operate
  title: ''
  type: Support
  url: https://spectralogic.com/support/
- group: company
  title: ''
  type: Blog
  url: https://spectralogic.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spectralogic.com/privacy/
- group: other
  href: https://artifacts.apis.io/spectra-logic/privacy/spectra-logic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spectra-logic-privacy-policy.yml
created: '2026-10-28'
description: Spectra Logic provides scalable, resilient data storage solutions for on-premises and cloud environments, helping organizations preserve, protect, and defend critical data. Their product portfolio includes tape libraries, object storage systems, and data management software designed for high availability and long-term retention.
image: https://spectralogic.com/wp-content/uploads/SpectraLogo-page.jpg
layout: provider
modified: '2026-10-28'
name: Spectra Logic
nav: Providers
network: true
overview: 'Spectra Logic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Storage, Enterprise, Backup, and Cloud.


  Spectra Logic''s developer surface includes documentation, support, engineering blog, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 12.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spectra-logic/spectra-logic-2026-11-03T143622.png
security:
- kind: domain-security
  name: Spectra Logic Domain Security
  slug: spectra-logic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spectra-logic
tags:
- Company
- Data Storage
- Enterprise
- Backup
- Cloud
website: https://spectralogic.com/
---
