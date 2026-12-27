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
- description: Biogaia provides probiotic products; their developer portal is not publicly documented.
  name: Biogaia API
  slug: biogaia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/biogaia/llms/biogaia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biogaia-llms.txt
- group: agent
  href: https://artifacts.apis.io/biogaia/well-known/biogaia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biogaia-well-known.yml
- group: other
  href: https://artifacts.apis.io/biogaia/hosts/biogaia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biogaia-hosts.yml
- group: other
  href: https://artifacts.apis.io/biogaia/vendors/biogaia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biogaia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biogaia.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biogaia.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.biogaia.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.biogaia.com/tools/recurring/login
- group: auth
  href: https://artifacts.apis.io/biogaia/security/biogaia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biogaia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biogaia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.biogaia.com/pages/science-and-research
- group: commercial
  href: https://artifacts.apis.io/biogaia/terms/biogaia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biogaia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biogaia/privacy/biogaia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biogaia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biogaia/eligibility/biogaia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biogaia-eligibility.yml
created: '2026-10-12'
description: BioGaia is a Swedish healthcare company specializing in probiotic research and products. It develops clinically studied probiotic strains for infants, children, and adults, focusing on gut health, immunity, and oral health. The company operates globally, offering products through retail and healthcare professional channels, and provides scientific resources and information on its website.
image: http://www.biogaia.com/cdn/shop/files/BioGaia_1200_x_628.jpg?v=1757694133
layout: provider
modified: '2026-10-12'
name: BioGaia
nav: Providers
network: true
overview: 'BioGaia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Probiotics, Healthcare, Sweden, Gut Health, and Consumer Products.


  BioGaia''s developer surface includes documentation and 13 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biogaia/biogaia-2026-11-03T121745.png
security:
- kind: domain-security
  name: BioGaia Domain Security
  slug: biogaia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biogaia
tags:
- Probiotics
- Healthcare
- Sweden
- Gut Health
- Consumer Products
website: https://www.biogaia.com/
---
