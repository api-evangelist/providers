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
  url: https://www.albertinvent.com/
- group: company
  title: ''
  type: Blog
  url: https://www.albertinvent.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.albertinvent.com/
- group: start
  title: ''
  type: Login
  url: https://app.albertinvent.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@albertinvent.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.albertinvent.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.albertinvent.com/privacy-policy
- group: other
  title: ''
  type: CaseStudies
  url: https://www.albertinvent.com/case-studies
- group: company
  title: ''
  type: Careers
  url: https://www.albertinvent.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.albertinvent.com/press
- group: auth
  href: https://artifacts.apis.io/albert/security/albert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/albert-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/albert/terms/albert-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/albert-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/albert/privacy/albert-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/albert-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/albert/eligibility/albert-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/albert-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/albert/ai-preferences/albert-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/albert-ai-preferences.yml
created: '2026-07-17'
description: Albert Invent (Albert Invent Corp.) builds an AI-native operating system for chemistry and materials R&D, giving scientists a unified platform for electronic lab notebooks, chemical drawing, experiment and formulation management, and machine-learning models trained on millions of molecular structures. The platform centralizes fragmented R&D data and workflows for teams inventing new materials across adhesives, coatings, batteries, and life sciences, with role-based access control and regulatory compliance coverage across hundreds of thousands of chemical substances. Albert Invent does not currently publish a public developer API or documentation (its docs surface is password-protected); this profile captures the company's public web, product, legal, and domain-security surface as a lead awaiting a public API. Headquartered in Oakland, California.
image: https://cdn.prod.website-files.com/68f0bb999f20ff63f3bd6be0/6914a850143ea48beadd5c53_svgviewer-output%20(2).svg
layout: provider
modified: '2026-07-17'
name: Albert
nav: Providers
network: true
overview: 'Albert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Chemistry, Materials Science, and R&D.


  Albert''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/albert/albert-2026-07-25T195540.png
security:
- kind: domain-security
  name: Albert Domain Security
  slug: albert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: albert
tags:
- Company
- Artificial Intelligence
- Chemistry
- Materials Science
- R&D
- Electronic Lab Notebook
- Machine Learning
- Life Sciences
- Formulation
website: https://www.albertinvent.com/
---
