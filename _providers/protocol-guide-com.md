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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Protocol Guide offers searchable EMS protocol data via its web interface. Pricing plans are listed at /pricing, but no public machine‑readable API specification was found.
  name: Protocol Guide API
  slug: protocol-guide-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://protocol-guide.com/support
- group: agent
  href: https://artifacts.apis.io/protocol-guide-com/llms/protocol-guide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/protocol-guide-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/protocol-guide-com/well-known/protocol-guide-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/protocol-guide-com-security.txt
- group: agent
  href: https://artifacts.apis.io/protocol-guide-com/well-known/protocol-guide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/protocol-guide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/protocol-guide-com/hosts/protocol-guide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protocol-guide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/protocol-guide-com/vendors/protocol-guide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protocol-guide-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/protocol-guide-com/security/protocol-guide-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/protocol-guide-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/protocol-guide-com/security/protocol-guide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protocol-guide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protocol-guide.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://protocol-guide.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://protocol-guide.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://protocol-guide.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://protocol-guide.com/privacy
coverage:
  checked: '2026-11-22'
  detail: Pricing page loads content via JavaScript, preventing machine‑readable discovery of an API spec.
  evidence:
  - status: 200
    url: https://protocol-guide.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Protocol Guide provides a searchable reference of EMS protocols from counties and states across the United States. Users can create free accounts to browse protocol books, view details, and download PDFs. The service aggregates publicly available protocol documents, offering a centralized tool for emergency medical services professionals to quickly locate and compare protocols. It is not a medical device, decision support system, or a substitute for official agency guidance.
image: https://protocol-guide.com/og-image.png
layout: provider
modified: '2026-11-22'
name: Protocol Guide
nav: Providers
network: true
overview: 'Protocol Guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EMS and Protocol Search.


  Protocol Guide''s developer surface includes pricing, support, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protocol Guide Domain Security
  slug: protocol-guide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Protocol Guide Vulnerability Disclosure
  slug: protocol-guide-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: protocol-guide-com
tags:
- EMS
- Protocol Search
website: https://protocol-guide.com/
---
