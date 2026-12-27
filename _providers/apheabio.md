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
  href: https://artifacts.apis.io/apheabio/hosts/apheabio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apheabio-hosts.yml
- group: other
  href: https://artifacts.apis.io/apheabio/vendors/apheabio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apheabio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aphea.bio/news
- group: auth
  href: https://artifacts.apis.io/apheabio/security/apheabio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apheabio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aphea.bio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aphea.bio/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aphea.bio/terms-and-conditions
- group: company
  title: ''
  type: AboutUs
  url: https://www.aphea.bio/company/about-us
- group: other
  title: ''
  type: Products
  url: https://www.aphea.bio/products
- group: other
  title: ''
  type: Technology
  url: https://www.aphea.bio/technology
- group: company
  title: ''
  type: Careers
  url: https://www.aphea.bio/company/careers
- group: other
  title: ''
  type: Sustainability
  url: https://www.aphea.bio/company/sustainability
- group: commercial
  href: https://artifacts.apis.io/apheabio/terms/apheabio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apheabio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apheabio/privacy/apheabio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apheabio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apheabio/eligibility/apheabio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apheabio-eligibility.yml
coverage:
  checked: 2026-09-25
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.aphea.bio.
  evidence:
  - status: no-response
    url: https://api.aphea.bio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Apheabio (Aphea.Bio) develops innovative biocontrol and biostimulant products for sustainable agriculture. Leveraging its APEXbio™ R&D platform, the company creates microbial‑based solutions that integrate with conventional and organic crop protection, aiming to improve yields, resilience, and environmental outcomes across the agricultural sector.
layout: provider
modified: '2026-09-25'
name: Apheabio
nav: Providers
network: true
overview: Apheabio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Biotechnology, Sustainability, and Biostimulants.
random_paper: 25
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apheabio/apheabio-2026-10-11T095905.png
security:
- kind: domain-security
  name: Apheabio Domain Security
  slug: apheabio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: apheabio
tags:
- Company
- Agriculture
- Biotechnology
- Sustainability
- Biostimulants
website: https://www.aphea.bio
---
