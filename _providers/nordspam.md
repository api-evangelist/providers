---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides DNSBL lookup capabilities; API access is available on request via the contact page.
  name: NordSpam API
  slug: nordspam-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/nordspam/hosts/nordspam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nordspam-hosts.yml
- group: other
  href: https://artifacts.apis.io/nordspam/vendors/nordspam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nordspam-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NordSpam
- group: auth
  href: https://artifacts.apis.io/nordspam/security/nordspam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nordspam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nordspam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nordspam.com/usage/
- group: operate
  title: ''
  type: Support
  url: https://www.nordspam.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nordspam.com/policy/
- group: other
  href: https://artifacts.apis.io/nordspam/eligibility/nordspam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nordspam-eligibility.yml
coverage:
  checked: '2026-10-28'
  detail: API access requires contacting via the contact page; no public endpoint is disclosed.
  evidence:
  - status: 200
    url: https://www.nordspam.com/usage/
  reason: sales-gate
  state: gated
created: '2026-10-28'
description: The NordSpam Project provides a DNS-based blacklist (DNSBL) service that helps prevent unwanted spam by maintaining reputation databases of domains and IP addresses. Users can query the service via DNS lookups to determine if an IP or domain is listed. The project offers public usage documentation, policy information, and support contact details, aiming to improve email security and reduce spam traffic across the internet.
image: https://www.nordspam.com/shield-logo.png
layout: provider
modified: '2026-10-28'
name: NordSpam
nav: Providers
network: true
overview: 'NordSpam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spam, DNSBL, Security, and Email.


  NordSpam''s developer surface includes documentation, support, and 7 more developer resources.'
plans:
- name: NordSpam Plans Pricing
  plan_count: 0
  slug: nordspam-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: NordSpam Rate Limits
  slug: nordspam-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nordspam/nordspam-2026-11-03T140302.png
security:
- kind: authentication
  name: NordSpam Authentication
  slug: nordspam-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: NordSpam Domain Security
  slug: nordspam-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nordspam
tags:
- Company
- Spam
- DNSBL
- Security
- Email
- Reputation
website: https://nordspam.com/
---
