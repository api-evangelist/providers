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
- group: agent
  href: https://artifacts.apis.io/kargo-com/well-known/kargo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kargo-com-well-known.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kargo.com/
- group: other
  href: https://artifacts.apis.io/kargo-com/hosts/kargo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kargo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kargo-com/vendors/kargo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kargo-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kargo.com/news
- group: auth
  href: https://artifacts.apis.io/kargo-com/security/kargo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kargo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kargo-com/security/kargo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kargo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kargo.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kargo.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kargo.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.kargo.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kargo
- group: commercial
  href: https://artifacts.apis.io/kargo-com/terms/kargo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kargo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kargo-com/privacy/kargo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kargo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kargo-com/eligibility/kargo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kargo-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kargo-com/data-license/kargo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kargo-com-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Docs at /assets-and-specs are served as a JavaScript shell, preventing machine-readable contract extraction.
  evidence:
  - status: 200
    url: https://www.kargo.com/assets-and-specs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Kargo provides a premium advertising platform that unifies technology, media, and creative to deliver digital ad experiences across all screens. Leveraging data intelligence and a proprietary creative engine, Kargo enables brands to create, activate, and measure campaigns on CTV, social, open web, and emerging platforms, offering end‑to‑end solutions from strategy to performance analytics.
layout: provider
modified: '2026-10-14'
name: Kargo
nav: Providers
network: true
overview: 'Kargo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Media, Technology, Marketing, and Platform.


  Kargo''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kargo-com/kargo-com-2026-11-03T134316.png
security:
- kind: domain-security
  name: Kargo Domain Security
  slug: kargo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kargo Trust Center
  slug: kargo-com-trust-center
  summary_line: ISO 27001
slug: kargo-com
tags:
- Advertising
- Media
- Technology
- Marketing
- Platform
- Company
website: https://www.kargo.com
---
