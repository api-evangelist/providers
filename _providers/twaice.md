---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://www.twaice.com/
- group: company
  title: ''
  type: Blog
  url: https://www.twaice.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TWAICE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twaice.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twaice.com/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.twaice.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.twaice.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twaice
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/TwaiceTech
- group: auth
  title: ''
  type: Compliance
  url: https://www.twaice.com/newsroom/twaice-achieves-iso-27001-certification
- group: design
  href: https://artifacts.apis.io/twaice/conformance/twaice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twaice-conformance.yml
- group: build
  href: https://artifacts.apis.io/twaice/packages/twaice-packages.yml
  title: ''
  type: Packages
  url: packages/twaice-packages.yml
- group: agent
  href: https://artifacts.apis.io/twaice/llms/twaice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twaice-llms.txt
- group: auth
  href: https://artifacts.apis.io/twaice/security/twaice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twaice-domain-security.yml
- group: other
  href: https://artifacts.apis.io/twaice/privacy/twaice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/twaice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/twaice/compliance/twaice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/twaice-compliance.yml
created: '2026-07-17'
description: TWAICE (TWAICE Technologies GmbH) is a Munich-based battery analytics software company. Its predictive analytics platform turns BMS data from battery energy storage systems (BESS) and electric-vehicle fleets into actionable insights for performance management, warranty management, safety monitoring, digital commissioning, and BESS reporting, alongside a battery simulation model library for engineers. Customers include BESS asset owners and operators, IPPs, utilities, automotive and bus/truck OEMs, and battery manufacturers. TWAICE is ISO 27001 certified, holds the automotive TISAX label, and is backed by investors including Creandum and Speedinvest. It publishes no public API or developer program; the platform is a closed SaaS.
image: https://github.com/TWAICE.png
layout: provider
modified: '2026-07-21'
name: Twaice
nav: Providers
network: true
overview: 'Twaice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Batteries, Battery Analytics, and Energy Storage.


  Twaice''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 15.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/twaice/twaice-2026-09-02T164604.png
security:
- kind: domain-security
  name: Twaice Domain Security
  slug: twaice-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: twaice
tags:
- Company
- Climate
- Batteries
- Battery Analytics
- Energy Storage
- Electric Vehicles
- Energy
- Predictive Analytics
- Software-as-a-Service
website: https://www.twaice.com/
---
