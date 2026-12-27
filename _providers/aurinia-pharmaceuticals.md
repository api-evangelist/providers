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
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/hosts/aurinia-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurinia-pharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/vendors/aurinia-pharmaceuticals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aurinia-pharmaceuticals-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auriniapharma.com/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auriniapharma.com/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.auriniapharma.com/news
- group: auth
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/security/aurinia-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurinia-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auriniapharma.com/
- group: commercial
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/terms/aurinia-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aurinia-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/privacy/aurinia-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aurinia-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/eligibility/aurinia-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aurinia-pharmaceuticals-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aurinia-pharmaceuticals/data-license/aurinia-pharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aurinia-pharmaceuticals-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Aurinia Pharmaceuticals does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.auriniapharma.com/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Aurinia Pharmaceuticals Inc. is a biopharmaceutical company focused on delivering therapies to people living with autoimmune diseases with high unmet medical needs. It develops innovative treatments targeting the underlying causes of autoimmune conditions, aiming to improve patient outcomes and quality of life through advanced science and clinical research.
image: https://cdn.prod.website-files.com/682c6d61ab20a1eae95adbc6/6855a9f5fd8972c4c57360cf_aurinia-share-image.jpg
layout: provider
modified: '2026-10-25'
name: Aurinia Pharmaceuticals
nav: Providers
network: true
overview: Aurinia Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biopharma, Autoimmune, Therapeutics, Clinical Research, and Biotechnology.
random_paper: 20
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 13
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
    operational_transparency: 0.0
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/aurinia-pharmaceuticals/aurinia-pharmaceuticals-2026-11-03T121328.png
security:
- kind: domain-security
  name: Aurinia Pharmaceuticals Domain Security
  slug: aurinia-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aurinia-pharmaceuticals
tags:
- Biopharma
- Autoimmune
- Therapeutics
- Clinical Research
- Biotechnology
website: https://www.auriniapharma.com/
---
