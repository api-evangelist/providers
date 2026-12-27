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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lightmatterinc/llms/lightmatterinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightmatterinc-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightmatter.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightmatter.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://lightmatter.com/news/
- group: company
  title: ''
  type: Blog
  url: https://lightmatter.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.lightmatter.co/
- group: other
  href: https://artifacts.apis.io/lightmatterinc/hosts/lightmatterinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightmatterinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightmatterinc/vendors/lightmatterinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightmatterinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lightmatterinc/security/lightmatterinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightmatterinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightmatter.com
coverage:
  checked: '2026-12-18'
  detail: Help site renders documentation via JavaScript, preventing machine-readable spec extraction.
  evidence:
  - status: 200
    url: https://help.lightmatter.co/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Lightmatterinc is a technology company that focuses on advanced photonic solutions for high‑performance computing and AI acceleration. The firm develops proprietary light‑matter integration platforms that aim to replace traditional silicon‑based processors with optical computing architectures, promising lower power consumption and higher throughput for data‑intensive workloads. While detailed public information is limited, the company positions itself within the emerging quantum‑photonic and AI hardware ecosystem, targeting enterprise and research customers seeking next‑generation compute capabilities.
image: https://lightmatter.com/wp-content/uploads/2021/02/cropped-logo-lm.png
layout: provider
modified: '2026-12-15'
name: Lightmatterinc
nav: Providers
network: true
overview: 'Lightmatterinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photonics, Artificial Intelligence, Computing, and Optical.


  Lightmatterinc''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightmatterinc/lightmatterinc-2026-12-08T224701.png
security:
- kind: domain-security
  name: Lightmatterinc Domain Security
  slug: lightmatterinc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lightmatterinc
tags:
- Company
- Photonics
- Artificial Intelligence
- Computing
- Optical
- Hardware
website: https://lightmatter.com
---
