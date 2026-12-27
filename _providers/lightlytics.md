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
  href: https://artifacts.apis.io/lightlytics/llms/lightlytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightlytics-llms.txt
- group: other
  href: https://artifacts.apis.io/lightlytics/hosts/lightlytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightlytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightlytics/vendors/lightlytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightlytics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stream.security/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.stream.security/blog-category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stream.security/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.stream.security/press
- group: company
  title: ''
  type: Blog
  url: https://www.stream.security/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stream.security/
- group: auth
  href: https://artifacts.apis.io/lightlytics/security/lightlytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightlytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stream.security
coverage:
  checked: '2026-12-06'
  detail: The provider's website and docs host return HTML pages but no machine‑readable API specifications were found.
  evidence:
  - status: 200
    url: https://www.stream.security
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lightlytics provides AI‑first autonomous detection and response solutions under the Stream Security brand. It helps security teams protect production environments at scale by automatically identifying, investigating, and remediating threats across cloud, SaaS, and on‑premise workloads. The platform combines real‑time posture management, cloud‑native detection, and automated remediation to reduce manual effort and improve security posture.
image: https://cdn.prod.website-files.com/5f05d585ae7f3b0c47bc77a4/67166fa0d1d0600f5c5d67e8_page-preview.png
layout: provider
modified: '2026-12-05'
name: Lightlytics
nav: Providers
network: true
overview: 'Lightlytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Lightlytics'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightlytics/lightlytics-2026-12-08T224703.png
security:
- kind: domain-security
  name: Lightlytics Domain Security
  slug: lightlytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightlytics
tags:
- Company
website: https://www.stream.security
---
