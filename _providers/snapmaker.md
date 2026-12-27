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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/snapmaker/conformance/snapmaker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapmaker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapmaker/llms/snapmaker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapmaker-llms.txt
- group: agent
  href: https://artifacts.apis.io/snapmaker/well-known/snapmaker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapmaker-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapmaker/hosts/snapmaker-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snapmaker-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapmaker/vendors/snapmaker-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snapmaker-vendors.yml
- group: build
  href: https://artifacts.apis.io/snapmaker/packages/snapmaker-packages.yml
  title: ''
  type: SDKs
  url: packages/snapmaker-packages.yml
- group: build
  href: https://artifacts.apis.io/snapmaker/packages/snapmaker-packages.yml
  title: ''
  type: Packages
  url: packages/snapmaker-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.snapmaker.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.snapmaker.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.snapmaker.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.snapmaker.com/blog/tag/guides/
- group: company
  title: ''
  type: Blog
  url: https://blog.snapmaker.com/
- group: auth
  href: https://artifacts.apis.io/snapmaker/security/snapmaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapmaker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.snapmaker.com
created: '2026-12-22'
description: Snapmaker designs and manufactures 3-in-1 modular 3D printers, laser engravers, and CNC machines for makers, educators, and professionals. The company provides hardware, software, filament, and an online community to support creative projects across prototyping, manufacturing, and learning.
layout: provider
modified: '2026-12-22'
name: Snapmaker
nav: Providers
network: true
overview: 'Snapmaker is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Hardware, Maker, and Education.


  Snapmaker''s developer surface includes support, documentation, engineering blog, and 11 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.47
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snapmaker Domain Security
  slug: snapmaker-domain-security
  summary_line: TLSv1.3 · DMARC
slug: snapmaker
tags:
- Company
- 3D Printing
- Hardware
- Maker
- Education
website: https://www.snapmaker.com
---
