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
- group: auth
  href: https://artifacts.apis.io/evergreen-theragnostics/security/evergreen-theragnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergreen-theragnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evergreentgn.com/
- group: company
  title: ''
  type: About
  url: https://www.evergreentgn.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.evergreentgn.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.evergreentgn.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evergreentgn.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evergreentgn.com/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evergreentgn
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/evergreen-theragnostics_stock/
- group: commercial
  href: https://artifacts.apis.io/evergreen-theragnostics/terms/evergreen-theragnostics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evergreen-theragnostics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evergreen-theragnostics/eligibility/evergreen-theragnostics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evergreen-theragnostics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/evergreen-theragnostics/data-license/evergreen-theragnostics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evergreen-theragnostics-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Evergreen Theragnostics is a cGMP radiopharmaceutical CDMO and drug developer whose product is manufactured radioligand doses, not software — its six-page WordPress marketing site has no developer, docs, or api subdomain (all three fail to resolve in DNS), no GitHub organization, and every /.well-known/ path returns the theme 404 page.
  evidence:
  - status: 404
    url: https://www.evergreentgn.com/.well-known/agent-card.json
  - status: 404
    url: https://www.evergreentgn.com/openapi.json
  - status: 404
    url: https://www.evergreentgn.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/evergreentgn
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Evergreen Theragnostics is a Springfield, New Jersey radiopharmaceutical company founded in 2019 that operates a cGMP contract development and manufacturing organization (CDMO) for therapeutic and diagnostic radiopharmaceuticals, alongside its own clinical pipeline of theragnostic pairs including the OCTEVY PET diagnostic imaging agent for neuroendocrine tumors. Its 14,000 square foot Springfield facility carries seven commercial-scale production suites, sterility lines, quality control and packaging space serving radioligand therapy developers. Lantheus Holdings completed its acquisition of the company on April 1, 2025, and Evergreen now operates as part of Lantheus. The company sells manufacturing services and drug products, not software: it publishes no developer program, no public API, and no machine-readable specifications.'
image: https://www.evergreentgn.com/wp-content/uploads/evergreen-theragnostics-og-img.jpg
layout: provider
modified: '2026-08-12'
name: Evergreen Theragnostics
nav: Providers
network: true
overview: 'Evergreen Theragnostics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmaceuticals, Life Sciences, and Manufacturing.


  Evergreen Theragnostics'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evergreen-theragnostics/evergreen-theragnostics-2026-09-02T145444.png
security:
- kind: domain-security
  name: Evergreen Theragnostics Domain Security
  slug: evergreen-theragnostics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: evergreen-theragnostics
tags:
- Company
- Healthcare
- Pharmaceuticals
- Life Sciences
- Manufacturing
- Radiopharmaceuticals
- Oncology
- Contract Manufacturing
- Medical Imaging
website: https://www.evergreentgn.com/
---
