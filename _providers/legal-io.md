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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Legal.io platform, providing endpoints for legal talent marketplace operations.
  name: Legal.io API
  slug: legalio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/legal-io/llms/legal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legal-io-llms.txt
- group: other
  href: https://artifacts.apis.io/legal-io/hosts/legal-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/legal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/legal-io/vendors/legal-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/legal-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legal.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legal.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.legal.io/blog
- group: auth
  href: https://artifacts.apis.io/legal-io/security/legal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.legal.io/
created: '2026-12-05'
description: Legal.io operates an enterprise legal marketplace connecting top legal talent with companies seeking specialized legal services. The platform offers a network of vetted lawyers, contract specialists, and legal professionals, providing tools for hiring, managing engagements, and accessing legal resources. It supports job listings, talent solutions, spend management, and industry‑specific legal solutions, aiming to streamline the procurement and execution of legal work for businesses.
image: https://assets-fastly.legal.io/caching/images/legalio_logos/meta-image-legalio.bc9765245066814e5e19756759ee5380.png?auto=webp
layout: provider
modified: '2026-12-05'
name: Legal.io
nav: Providers
network: true
overview: 'Legal.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Marketplace, and Talent.


  Legal.io''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/legal-io/legal-io-2026-12-08T224300.png
security:
- kind: domain-security
  name: Legal.io Domain Security
  slug: legal-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: legal-io
tags:
- Company
- Legal Tech
- Marketplace
- Talent
website: https://www.legal.io/
---
