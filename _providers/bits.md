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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Public API for Bits credit‑builder card and money‑app services. Documentation is available on the website but no machine‑readable contract was found.
  name: Bits API
  slug: bits-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/bits/conformance/bits-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bits-conformance.yml
- group: other
  href: https://artifacts.apis.io/bits/hosts/bits-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bits-hosts.yml
- group: other
  href: https://artifacts.apis.io/bits/vendors/bits-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bits-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbits.app/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.getbits.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbits.app/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bits/security/bits-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bits-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbits.app
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are static HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.getbits.app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Bits provides a credit‑builder card and money‑app for first‑time credit users in the United Kingdom. It offers a soft‑check eligibility decision within 60 seconds, reports to all three major credit bureaus, and operates under FCA‑regulated firm Fea Card Limited (Company No 11620703). The service aims to help users build credit responsibly with transparent pricing and no hidden fees.
image: https://www.getbits.app/opengraph-image
layout: provider
modified: '2026-12-10'
name: Bits
nav: Providers
network: true
overview: 'Bits is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Builder, United Kingdom, and Money App.


  Bits'' developer surface includes support and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 12.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bits Domain Security
  slug: bits-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bits
tags:
- Company
- Fintech
- Credit Builder
- United Kingdom
- Money App
website: https://www.getbits.app
---
