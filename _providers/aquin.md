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
  href: https://artifacts.apis.io/aquin/hosts/aquin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aquin-hosts.yml
- group: other
  href: https://artifacts.apis.io/aquin/vendors/aquin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aquin-vendors.yml
- group: build
  href: https://artifacts.apis.io/aquin/packages/aquin-packages.yml
  title: ''
  type: SDKs
  url: packages/aquin-packages.yml
- group: build
  href: https://artifacts.apis.io/aquin/packages/aquin-packages.yml
  title: ''
  type: Packages
  url: packages/aquin-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aquin.app/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AquinF03
- group: auth
  href: https://artifacts.apis.io/aquin/security/aquin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aquin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aquin.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aquin.app/aq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aquin.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aquin.app/privacy-policy
- group: commercial
  title: ''
  type: License
  url: https://www.aquin.app/license
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.aquin.app/acceptable-use-policy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.aquin.app/security-policy
- group: company
  title: ''
  type: Careers
  url: https://www.aquin.app/careers
- group: commercial
  href: https://artifacts.apis.io/aquin/terms/aquin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aquin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aquin/privacy/aquin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aquin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aquin/eligibility/aquin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aquin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aquin/ai-preferences/aquin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aquin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aquin/data-license/aquin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aquin-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://aquin.app/
  reason: no-developer-program
  state: none
created: '2026-10-16'
description: Aquin Labs provides a developer environment for foundation models, offering libraries, frameworks, and tools to build, train, and interpret large AI models. Their platform supports applied machine learning across physics, life sciences, industrial and frontier verticals, emphasizing safety, precision, and open-source tooling. Backed by programs like Emergent Ventures, NVIDIA Inception, and Founders Inc, Aquin aims to accelerate ML development with reproducible, responsible AI workflows.
image: https://www.aquin.app/logo.png
layout: provider
modified: '2026-10-16'
name: Aquin
nav: Providers
network: true
overview: 'Aquin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Foundation Models, Open Source, and Research.


  Aquin''s developer surface includes documentation and 19 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 16.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aquin Domain Security
  slug: aquin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aquin
tags:
- Artificial Intelligence
- Machine Learning
- Foundation Models
- Open Source
- Research
website: https://aquin.app/
---
