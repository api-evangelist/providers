---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/3t-biosciences/hosts/3t-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3t-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/3t-biosciences/vendors/3t-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3t-biosciences-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://3tbiosciences.com/team/
- group: company
  title: ''
  type: Website
  url: https://3tbiosciences.com/
- group: company
  title: ''
  type: About
  url: https://3tbiosciences.com/about/
- group: company
  title: ''
  type: Blog
  url: https://3tbiosciences.com/news/
- group: other
  title: ''
  type: Publications
  url: https://3tbiosciences.com/publications/
- group: company
  title: ''
  type: Careers
  url: https://3tbiosciences.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://3tbiosciences.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://3tbiosciences.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://3tbiosciences.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/3tbiosciences/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/3tbio
- group: auth
  href: https://artifacts.apis.io/3t-biosciences/security/3t-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3t-biosciences-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/3t-biosciences/terms/3t-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/3t-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/3t-biosciences/privacy/3t-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/3t-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/3t-biosciences/eligibility/3t-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/3t-biosciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/3t-biosciences/ai-preferences/3t-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/3t-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/3t-biosciences/data-license/3t-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/3t-biosciences-data-license.yml
created: '2026-07-17'
description: 3T Biosciences is a clinical-stage immunotherapy company based in South San Francisco, developing next-generation T-cell receptor (TCR) therapeutics for solid tumors and other immune-mediated diseases. Founded in 2017 on research from K. Christopher Garcia's lab at Stanford University, the company operates its proprietary 3T-TRACE (T-Cell Receptor Antigen and Cross-reactivity Evaluation) platform, which combines high-diversity yeast-display target libraries with active machine-learning to screen billions of protein fragments and identify novel shared TCR targets and specificities. 3T has raised a $40M Series A from Westlake Village BioPartners and Lightspeed Venture Partners and has struck cancer-immunotherapy collaborations with Boehringer Ingelheim worth up to $268M in milestones. This profile was surfaced as a portfolio company of CRV and enriched into the API Evangelist network; 3T publishes no public developer API, SDK, or specification surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/3t-biosciences.png
layout: provider
modified: '2026-07-17'
name: 3T Biosciences
nav: Providers
network: true
overview: '3T Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunotherapy, Oncology, and TCR Therapeutics.


  3T Biosciences'' developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/3t-biosciences/3t-biosciences-2026-07-25T181157.png
security:
- kind: authentication
  name: 3T Biosciences Authentication
  slug: 3t-biosciences-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: 3T Biosciences Domain Security
  slug: 3t-biosciences-domain-security
  summary_line: TLSv1.3
slug: 3t-biosciences
tags:
- Company
- Biotechnology
- Immunotherapy
- Oncology
- TCR Therapeutics
- Cell Therapy
- Drug Discovery
- Machine Learning
website: https://3tbiosciences.com/
---
