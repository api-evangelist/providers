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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/winmore/hosts/winmore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/winmore-hosts.yml
- group: build
  href: https://artifacts.apis.io/winmore/integrations/winmore-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/winmore-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/winmore/security/winmore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winmore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.winmore.io/
- group: other
  title: ''
  type: Product
  url: https://www.winmore.io/product
- group: company
  title: ''
  type: AboutUs
  url: https://www.winmore.io/about
- group: company
  title: ''
  type: Careers
  url: https://www.winmore.io/careers
- group: operate
  title: ''
  type: Support
  url: https://www.winmore.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.winmore.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.winmore.io/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/winmorebusiness
created: '2026-12-25'
description: Winmore (formerly Lanetix) is a logistics software company whose AI-native platform automates the end-to-end freight buying and selling process. It connects logistics rate and pricing management, contracts, bids and tenders, and execution into profit-aware decisions for freight forwarders, brokers, carriers and other logistics service providers across transport modes. Winmore does not publish a public developer API, documentation or developer portal on its website.
image: https://framerusercontent.com/images/4cuDdc7Rw9coeTsh7lxWwsKtOy0.png
layout: provider
modified: '2026-12-25'
name: Winmore
nav: Providers
network: true
overview: 'Winmore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Transportation, and Pricing.


  Winmore''s developer surface includes support and 10 more developer resources.'
plans:
- name: Winmore Plans Pricing
  plan_count: 0
  slug: winmore-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Winmore Rate Limits
  slug: winmore-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Winmore Domain Security
  slug: winmore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: winmore
tags:
- Company
- Logistics
- Freight
- Transportation
- Pricing
- Procurement
- Artificial Intelligence
- Software-as-a-Service
website: https://www.winmore.io/
---
