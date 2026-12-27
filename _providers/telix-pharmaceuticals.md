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
- group: agent
  href: https://artifacts.apis.io/telix-pharmaceuticals/llms/telix-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telix-pharmaceuticals-llms.txt
- group: other
  href: https://artifacts.apis.io/telix-pharmaceuticals/hosts/telix-pharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telix-pharmaceuticals-hosts.yml
- group: other
  href: https://artifacts.apis.io/telix-pharmaceuticals/vendors/telix-pharmaceuticals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telix-pharmaceuticals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/telix-pharmaceuticals/security/telix-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telix-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telixpharma.com/
- group: company
  title: ''
  type: Blog
  url: https://telixpharma.com/news-views/
- group: operate
  title: ''
  type: Support
  url: https://telixpharma.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://telixpharma.com/careers/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.telixpharma.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telixpharma.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telixpharma.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/telixpharma
- group: other
  title: ''
  type: X
  url: https://x.com/TelixPharma
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/TelixPharma
- group: commercial
  href: https://artifacts.apis.io/telix-pharmaceuticals/terms/telix-pharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telix-pharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telix-pharmaceuticals/privacy/telix-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telix-pharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telix-pharmaceuticals/eligibility/telix-pharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telix-pharmaceuticals-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/telix-pharmaceuticals/ai-preferences/telix-pharmaceuticals-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/telix-pharmaceuticals-ai-preferences.yml
created: '2026-10-22'
description: Telix Pharmaceuticals Limited is a biopharmaceutical company headquartered at 55 Flemington Road, North Melbourne, Australia, developing radiopharmaceuticals for diagnostic imaging and targeted radiation therapy (theranostics). Its stated mission is to help people with cancer and rare diseases live longer, better quality lives, with focus areas in urologic oncology (prostate and kidney cancers), neuro-oncology and other solid tumors, bone and blood cancers, plus MedTech and manufacturing solutions. No public developer API, developer portal or API documentation was found on telixpharma.com.
image: https://telixpharma.com/wp-content/uploads/2025/09/Telix-Logo.svg
layout: provider
modified: '2026-10-22'
name: Telix Pharmaceuticals
nav: Providers
network: true
overview: 'Telix Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Radiopharmaceuticals, and Oncology.


  Telix Pharmaceuticals'' developer surface includes engineering blog, support, YouTube channel, and 15 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/telix-pharmaceuticals/telix-pharmaceuticals-2026-11-03T144427.png
security:
- kind: domain-security
  name: Telix Pharmaceuticals Domain Security
  slug: telix-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: telix-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Radiopharmaceuticals
- Oncology
- Precision Medicine
- Healthcare
- Australia
website: https://telixpharma.com/
---
