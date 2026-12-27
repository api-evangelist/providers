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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rvshare/llms/rvshare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rvshare-llms.txt
- group: agent
  href: https://artifacts.apis.io/rvshare/well-known/rvshare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rvshare-well-known.yml
- group: other
  href: https://artifacts.apis.io/rvshare/hosts/rvshare-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rvshare-hosts.yml
- group: other
  href: https://artifacts.apis.io/rvshare/vendors/rvshare-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rvshare-vendors.yml
- group: build
  href: https://artifacts.apis.io/rvshare/packages/rvshare-packages.yml
  title: ''
  type: SDKs
  url: packages/rvshare-packages.yml
- group: build
  href: https://artifacts.apis.io/rvshare/packages/rvshare-packages.yml
  title: ''
  type: Packages
  url: packages/rvshare-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rvshare.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.rvshare.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rvshare.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://rvshare.com/press
- group: company
  title: ''
  type: Blog
  url: https://rvshare.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.rvshare.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rvshare
- group: auth
  href: https://artifacts.apis.io/rvshare/security/rvshare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rvshare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rvshare.com
created: '2026-12-20'
description: RVshare operates a peer‑to‑peer marketplace that connects travelers with privately owned RVs across the United States. It enables renters to book travel trailers, camper vans, motorhomes and other RV types for delivery, on‑site stays or pickup, and includes built‑in insurance, identity verification and 24/7 roadside assistance.
image: https://rvshare.com/assets/media/images/og_images/fallback-609b73e702fa1f030ac46f6f465f85b0.png
layout: provider
modified: '2026-12-20'
name: RVshare
nav: Providers
network: true
overview: 'RVshare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include RV Rental, Peer-to-Peer Marketplace, Travel, Delivery Service, and Roadside Assistance.


  RVshare''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.29
      facet: regulatory
      mean: 16.6
      score: 14.7
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RVshare Domain Security
  slug: rvshare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rvshare
tags:
- RV Rental
- Peer-to-Peer Marketplace
- Travel
- Delivery Service
- Roadside Assistance
- Insurance
- Identity Verification
website: https://rvshare.com
---
