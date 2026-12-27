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
- description: API reference not publicly documented
  name: Vistaprint API
  slug: vistaprint-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vistaprintlimited/security/vistaprintlimited-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vistaprintlimited-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vistaprintlimited/well-known/vistaprintlimited-vistaprint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vistaprintlimited-vistaprint-security.txt
- group: auth
  href: https://artifacts.apis.io/vistaprintlimited/well-known/vistaprintlimited-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vistaprintlimited-security.txt
- group: agent
  href: https://artifacts.apis.io/vistaprintlimited/well-known/vistaprintlimited-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vistaprintlimited-well-known.yml
- group: other
  href: https://artifacts.apis.io/vistaprintlimited/hosts/vistaprintlimited-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vistaprintlimited-hosts.yml
- group: other
  href: https://artifacts.apis.io/vistaprintlimited/vendors/vistaprintlimited-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vistaprintlimited-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vistaprint.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.vistaprint.com/customer-care/help-center/
- group: auth
  href: https://artifacts.apis.io/vistaprintlimited/security/vistaprintlimited-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vistaprintlimited-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vistaprintlimited/security/vistaprintlimited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistaprintlimited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vistaprint.com
created: '2026-12-24'
description: VistaPrint is a global e‑commerce company that provides online printing services and marketing materials for small businesses, consumers and enterprises. It offers a wide range of customizable products such as business cards, flyers, banners, signage, promotional items, and digital marketing solutions. The company emphasizes easy design tools, fast production, and worldwide shipping, positioning itself as a partner for branding and advertising needs.
layout: provider
modified: '2026-12-24'
name: Vistaprint
nav: Providers
network: true
overview: 'Vistaprint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, E-Commerce, Marketing, Small Business, and Custom Products.


  Vistaprint''s developer surface includes support and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vistaprint Domain Security
  slug: vistaprintlimited-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vistaprint Vulnerability Disclosure
  slug: vistaprintlimited-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vistaprintlimited
tags:
- Printing
- E-Commerce
- Marketing
- Small Business
- Custom Products
website: https://www.vistaprint.com
---
