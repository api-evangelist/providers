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
- group: other
  href: https://artifacts.apis.io/signatureaviation/hosts/signatureaviation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/signatureaviation-hosts.yml
- group: other
  href: https://artifacts.apis.io/signatureaviation/vendors/signatureaviation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/signatureaviation-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.signatureaviation.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.signatureaviation.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signatureaviation.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.signatureaviation.com/news
- group: auth
  href: https://artifacts.apis.io/signatureaviation/security/signatureaviation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signatureaviation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://signatureaviation.com
coverage:
  checked: '2026-12-14'
  detail: The main site returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://signatureaviation.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Signature Aviation is a leading provider of private aviation terminal services and Fixed Base Operations (FBOs) across the United States. With a network of more than 200 terminals, the company delivers comprehensive hospitality solutions, including lounge access, catering, ground handling, and concierge services for business travelers, government officials, and charter flight operators. Their offerings support operating teams with dedicated staff, state‑of‑the‑art facilities, and tailored amenities to ensure seamless travel experiences for high‑net‑worth clients and aviation partners.
layout: provider
modified: '2026-12-14'
name: Signature Aviation
nav: Providers
network: true
overview: 'Signature Aviation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, FBO, Private-Jet, and Hospitality.


  Signature Aviation''s developer surface includes support and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 8.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Signature Aviation Domain Security
  slug: signatureaviation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signatureaviation
tags:
- Company
- Aviation
- FBO
- Private-Jet
- Hospitality
website: https://signatureaviation.com
---
