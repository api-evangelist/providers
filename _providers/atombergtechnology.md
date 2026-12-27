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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Atomberg's smart home appliance APIs.
  name: Atomberg API
  slug: atomberg-api
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://atomberg.com/blogs/blog.atom
- group: agent
  href: https://artifacts.apis.io/atombergtechnology/llms/atombergtechnology-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atombergtechnology-llms.txt
- group: agent
  href: https://artifacts.apis.io/atombergtechnology/well-known/atombergtechnology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atombergtechnology-well-known.yml
- group: other
  href: https://artifacts.apis.io/atombergtechnology/hosts/atombergtechnology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atombergtechnology-hosts.yml
- group: other
  href: https://artifacts.apis.io/atombergtechnology/vendors/atombergtechnology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atombergtechnology-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://media-dev.atomberg.com/media/pdf/Atomberg-Code-of-Conduct.pdf?v=10
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.atomberg.com/
- group: auth
  href: https://artifacts.apis.io/atombergtechnology/security/atombergtechnology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atombergtechnology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomberg.com
- group: docs
  title: ''
  type: Documentation
  url: https://atomberg.com/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://atomberg.com/pages/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://atomberg.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomberg.com/pages/customer-policy
- group: company
  title: ''
  type: Blog
  url: https://atomberg.com/blogs/blog
- group: other
  href: https://artifacts.apis.io/atombergtechnology/privacy/atombergtechnology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atombergtechnology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atombergtechnology/eligibility/atombergtechnology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atombergtechnology-eligibility.yml
coverage:
  checked: 2026-09-26
  detail: Only GraphQL endpoint discovered; no OpenAPI or other machine-readable contract found.
  evidence:
  - status: 0
    url: https://api.atomberg.com/openapi.json
  - status: 404
    url: https://dev.atomberg.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Atomberg is an Indian smart home appliance brand offering energy‑efficient ceiling fans, mixer grinders, water purifiers, juicers and smart locks. Founded with a focus on cutting‑edge technology and design, the company emphasizes low power consumption, durability and modern aesthetics for contemporary homes. Their product line integrates IoT features and aims to provide sustainable solutions for everyday living, serving customers across India and expanding globally.
image: http://atomberg.com/cdn/shop/files/Atomberg-logo_1.svg?v=1786346457
layout: provider
modified: '2026-10-06'
name: Atombergtechnology
nav: Providers
network: true
overview: 'Atombergtechnology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Home, Appliances, India, and Energy-Efficient.


  Atombergtechnology''s developer surface includes documentation, support, engineering blog, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 15.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atombergtechnology/atombergtechnology-2026-10-11T100736.png
security:
- kind: domain-security
  name: Atombergtechnology Domain Security
  slug: atombergtechnology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atombergtechnology
tags:
- Company
- Smart Home
- Appliances
- India
- Energy-Efficient
website: https://atomberg.com
---
