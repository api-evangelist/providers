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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/oneshield/security/oneshield-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oneshield-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oneshield/llms/oneshield-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oneshield-llms.txt
- group: company
  title: ''
  type: Website
  url: https://oneshield.com/
- group: company
  title: ''
  type: About
  url: https://oneshield.com/about/
- group: company
  title: ''
  type: Blog
  url: https://oneshield.com/knowledge-hub/
- group: operate
  title: ''
  type: Support
  url: https://oneshield.com/services/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oneshield.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://oneshield.com/os-demo/
- group: other
  href: https://artifacts.apis.io/oneshield/privacy/oneshield-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oneshield-privacy-policy.yml
created: '2026-07-17'
description: OneShield Software provides core insurance platform solutions for property and casualty (P&C) insurers, managing general agents (MGAs), program administrators, and insurance startups. Its two platforms — OneShield Enterprise, a comprehensive cloud/SaaS core suite, and OneShield Market Solutions (OMS), a preconfigured SaaS offering — cover policy administration, billing, claims, rating, product configuration, relationship management, business intelligence, and analytics across more than 90 lines of business. OneShield exposes RESTful and SOAP integration services (XML/JSON) through its Services Designer and OMS API integration suite, but publishes no public developer portal or OpenAPI; API access is provisioned to customers and implementation partners. Headquartered in Marlborough, Massachusetts with offices in India, OneShield is backed by investors including Bain Capital and Earlybird Venture Capital.
image: https://oneshield.com/wp-content/uploads/2022/10/OS_logo_new.svg
layout: provider
modified: '2026-07-20'
name: OneShield
nav: Providers
network: true
overview: 'OneShield is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Property and Casualty, and Policy Administration.


  OneShield''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oneshield/oneshield-2026-08-07T190342.png
security:
- kind: domain-security
  name: OneShield Domain Security
  slug: oneshield-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oneshield
tags:
- Company
- Insurance
- Insurtech
- Property and Casualty
- Policy Administration
- Billing
- Claims
- Core Systems
- Software-as-a-Service
- MGA
website: https://oneshield.com/
---
