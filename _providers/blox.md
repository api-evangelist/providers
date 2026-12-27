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
- group: company
  title: ''
  type: Website
  url: https://www.bloxbuilt.com/
- group: company
  title: ''
  type: About
  url: https://www.bloxbuilt.com/about
- group: other
  title: ''
  type: Products
  url: https://www.bloxbuilt.com/products
- group: company
  title: ''
  type: News
  url: https://www.bloxbuilt.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.bloxbuilt.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.bloxbuilt.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloxbuilt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloxbuilt.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BLOXBuilt
- group: auth
  href: https://artifacts.apis.io/blox/security/blox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blox-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/blox/terms/blox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blox/privacy/blox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blox/eligibility/blox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blox/ai-preferences/blox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blox-ai-preferences.yml
coverage:
  checked: '2026-08-07'
  detail: BLOX manufactures prefabricated healthcare buildings — its product ships on a truck, and bloxbuilt.com has no /developers, /docs or /api path at all (the site's own 404 handler answers each one), while the BLOXBuilt GitHub org's five public repos are internal 2016 Revit/portal projects, four of them empty.
  evidence:
  - status: 404
    url: https://www.bloxbuilt.com/developers
  - status: 404
    url: https://www.bloxbuilt.com/openapi.json
  - status: 404
    url: https://www.bloxbuilt.com/llms.txt
  - status: 404
    url: https://www.bloxbuilt.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/BLOXBuilt/repos
  reason: not-a-software-company
  state: none
created: '2026-08-07'
description: BLOX is a Bessemer, Alabama design-manufacture-construct (DMC) company that describes itself as the largest manufacturer of healthcare buildings in the United States. Founded in 2010-2011 as a spinoff of Giattina Aycock Architecture Studio by Chris Giattina, BLOX designs, prefabricates and installs modular medical buildings and building components — freestanding emergency departments, acute-care patient-room modules, primary-care clinics and full hospitals — from a former Pullman Standard railcar plant in the Interstate Industrial Park. Customers include HCA Healthcare, Encompass Health, Universal Health Services and Walmart Health. The company is privately held and its shares appear on secondary-market venues such as Forge Global. BLOX publishes no developer program, no public API, and no machine-readable specification; its software work is internal tooling for the DMC delivery system rather than a product.
image: https://avatars.githubusercontent.com/u/22823827?v=4
layout: provider
modified: '2026-08-07'
name: Blox
nav: Providers
network: true
overview: 'Blox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Modular Construction, Prefabrication, and Manufacturing.


  Blox''s developer surface includes product news and 13 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance: null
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
screenshot: https://apis.io/screenshots/blox/blox-2026-08-07T162639.png
security:
- kind: domain-security
  name: Blox Domain Security
  slug: blox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blox
tags:
- Company
- Construction
- Modular Construction
- Prefabrication
- Manufacturing
- Healthcare Facilities
- Architecture
- Building Technology
website: https://www.bloxbuilt.com/
---
