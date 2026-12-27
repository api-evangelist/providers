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
  href: https://artifacts.apis.io/point2technology/hosts/point2technology-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/point2technology-hosts.yml
- group: other
  href: https://artifacts.apis.io/point2technology/vendors/point2technology-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/point2technology-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.point2tech.com/en/design-development
- group: company
  title: ''
  type: Newsroom
  url: https://point2tech.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://point2tech.com/company/team/
- group: auth
  href: https://artifacts.apis.io/point2technology/security/point2technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/point2technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://point2tech.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://point2tech.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.point2tech.com/en/design-development/legal
- group: operate
  title: ''
  type: Contact
  url: https://point2tech.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://point2tech.com/company/careers/
- group: company
  title: ''
  type: Investors
  url: https://point2tech.com/company/investors/
- group: other
  title: ''
  type: Products
  url: https://point2tech.com/products/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/point2-technology
coverage:
  checked: '2026-12-24'
  detail: Point2 Technology is a fabless semiconductor (SoC/retimer) company whose site and HubSpot-hosted support center (support.point2tech.com) document hardware products only; neither names an API, SDK, spec or developer program, and api.point2tech.com does not resolve.
  evidence:
  - status: 200
    url: https://point2tech.com
  - status: 200
    url: https://support.point2tech.com/en/design-development
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Point2 Technology Inc., headquartered in San Jose, California, is a fabless semiconductor company developing ultra-low-power, high-speed connectivity SoCs and reference design platforms for next-generation AI data centers and 5G infrastructure. Its portfolio includes e-Tube RF transmission over plastic waveguide for terabit-scale AI interconnects, UltraWire 56G and 112G PAM4 smart retimers for 400G and 800G active electrical cables, the UltraRange 25G electronic dispersion compensation (EDC) SoC, the C-Tube 400G AEC and the RangeXtender 25G DWDM module. It offers technical support and software license terms through its support center; it does not publish a public API.
image: https://point2tech.com/wp-content/uploads/2022/04/Point2-Icon.png
layout: provider
modified: '2026-12-24'
name: Point2 Technology Inc.
nav: Providers
network: true
overview: 'Point2 Technology Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, AIInterconnect, 5G, and Semiconductors.


  Point2 Technology Inc.''s developer surface includes support and 13 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 9.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Point2 Technology Inc. Domain Security
  slug: point2technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: point2technology
tags:
- Company
- Data Center
- AIInterconnect
- 5G
- Semiconductors
- Connectivity
- Low Power
website: https://point2tech.com
---
