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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/koopscan-com/llms/koopscan-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koopscan-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/koopscan-com/well-known/koopscan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koopscan-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/koopscan-com/hosts/koopscan-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koopscan-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koopscan-com/vendors/koopscan-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koopscan-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/koopscan-com/security/koopscan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koopscan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koopscan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://koopscan.com/nl/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koopscan.com/nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koopscan.com/nl/terms
- group: company
  title: ''
  type: Blog
  url: https://koopscan.com/nl/blog
coverage:
  checked: '2026-11-14'
  detail: No API documentation or machine-readable contracts were found on the provider's site.
  evidence:
  - status: 200
    url: https://koopscan.com/
  reason: not-a-software-company
  state: none
created: '2026-11-13'
description: Koopscan provides an automated risk assessment service for Dutch homeowners association (VvE) documents. By uploading financial statements, maintenance plans, and meeting minutes, the platform generates a risk report in plain Dutch, helping buyers understand potential liabilities before purchasing an apartment. The service is independent, free for buyers, and hosted in the EU with GDPR compliance. Founded by Dzmitry Savinkou in Rotterdam, Koopscan aims to increase transparency in the real‑estate market.
layout: provider
modified: '2026-11-13'
name: Koopscan
nav: Providers
network: true
overview: 'Koopscan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Due Diligence and VvE.


  Koopscan''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koopscan-com/koopscan-com-2026-12-08T223338.png
security:
- kind: domain-security
  name: Koopscan Domain Security
  slug: koopscan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koopscan-com
tags:
- Due Diligence
- VvE
website: https://koopscan.com/
---
