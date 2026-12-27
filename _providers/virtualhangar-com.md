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
  href: https://artifacts.apis.io/virtualhangar-com/hosts/virtualhangar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/virtualhangar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/virtualhangar-com/vendors/virtualhangar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/virtualhangar-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://virtualhangar.com/terms-of-service/
- group: start
  title: ''
  type: SignUp
  url: https://virtualhangar.com/affiliate-program/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virtualhangar.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://virtualhangar.com/tag/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://virtualhangar.com/news/
- group: auth
  href: https://artifacts.apis.io/virtualhangar-com/security/virtualhangar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtualhangar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://virtualhangar.com/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the provider's API host.
  evidence:
  - status: 0
    url: https://api.virtualhangar.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Virtual Hangar is a private jet charter platform and marketplace that modernizes private aviation with AI‑driven flight connectivity, offering members real‑time access to a vetted fleet of over 3,500 aircraft, flexible booking, and dedicated flight advisors. The company provides a comprehensive suite of services including membership plans, empty‑leg deals, aircraft buying and selling, and a safety‑focused operating system for seamless travel.
image: https://virtualhangar.com/wp-content/uploads/2024/05/131700011.jpg
layout: provider
modified: '2026-11-28'
name: Virtual Hangar
nav: Providers
network: true
overview: 'Virtual Hangar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Private-Jet, Marketplace, and Technology.


  Virtual Hangar''s developer surface includes signup flow, pricing, and 7 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Virtual Hangar Domain Security
  slug: virtualhangar-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: virtualhangar-com
tags:
- Company
- Aviation
- Private-Jet
- Marketplace
- Technology
- Artificial Intelligence
website: https://virtualhangar.com/
---
