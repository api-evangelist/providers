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
api_count: 1
apis:
- description: Public API for managing NextDNS profiles, analytics, logs, and settings.
  name: NextDNS API
  slug: nextdns-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nextdns/hosts/nextdns-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nextdns-hosts.yml
- group: other
  href: https://artifacts.apis.io/nextdns/vendors/nextdns-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nextdns-vendors.yml
- group: build
  href: https://artifacts.apis.io/nextdns/packages/nextdns-packages.yml
  title: ''
  type: SDKs
  url: packages/nextdns-packages.yml
- group: build
  href: https://artifacts.apis.io/nextdns/packages/nextdns-packages.yml
  title: ''
  type: Packages
  url: packages/nextdns-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextdns
- group: auth
  href: https://artifacts.apis.io/nextdns/security/nextdns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextdns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nextdns.io/
- group: docs
  title: ''
  type: Documentation
  url: https://nextdns.github.io/api/
- group: docs
  title: ''
  type: APIReference
  url: https://nextdns.github.io/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://nextdns.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.nextdns.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextdns.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/d/1gG2nq9fQ5lOyTlWXo5GIm7kEpcgZxFc22w11qvkLZ0o/preview
- group: other
  href: https://artifacts.apis.io/nextdns/privacy/nextdns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nextdns-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found; standard spec URLs returned 404 or HTML shells.
  evidence:
  - status: 404
    url: https://api.nextdns.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: NextDNS provides a DNS filtering service that protects users from security threats, blocks ads and trackers, and offers parental controls. It offers a public API for managing profiles, analytics, logs, and settings, enabling integration with custom applications and automation.
image: https://nextdns.io/static/og-image.jpg
layout: provider
modified: '2026-10-28'
name: NextDNS
nav: Providers
network: true
overview: 'NextDNS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DNS, Security, Privacy, Filtering, and Analytics.


  NextDNS''s developer surface includes documentation, API reference, pricing, support, and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/nextdns/nextdns-2026-11-03T140202.png
security:
- kind: domain-security
  name: NextDNS Domain Security
  slug: nextdns-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nextdns
tags:
- DNS
- Security
- Privacy
- Filtering
- Analytics
website: https://nextdns.io/
---
