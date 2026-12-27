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
  type: BlogRSS
  url: https://resources.flatiron.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://flatiron.com
- group: company
  title: ''
  type: Blog
  url: https://resources.flatiron.com
- group: operate
  title: ''
  type: Support
  url: https://flatiron.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flatironhealth.legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flatironhealth.legal/hubfs/legal/5526%20-%20Final%20-%20Website%20Privacy%20Notice.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flatironhealth
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flatiron.com
- group: design
  href: https://artifacts.apis.io/flatiron-health/lifecycle/flatiron-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flatiron-health-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/flatiron-health/security/flatiron-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flatiron-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/flatiron-health/terms/flatiron-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flatiron-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flatiron-health/privacy/flatiron-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flatiron-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flatiron-health/eligibility/flatiron-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flatiron-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flatiron-health/ai-preferences/flatiron-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flatiron-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flatiron-health/data-license/flatiron-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flatiron-health-data-license.yml
created: '2026-07-17'
description: Flatiron Health is a healthcare technology company focused on oncology, combining real-world data from millions of cancer patients with software and AI to support life sciences research and clinical care. Its platforms include OncoEMR and OncoCloud for oncology practices, Flatiron Vessel (clinical research EDC, formerly Protocol First) and Clinical Pipe for clinical trials, and real-world evidence products for life sciences. Flatiron data has informed thousands of peer-reviewed publications and regulatory submissions. The company is part of Roche.
image: https://avatars.githubusercontent.com/u/1882640?s=200&v=4
layout: provider
modified: '2026-10-06'
name: Flatiron Health
nav: Providers
network: true
overview: 'Flatiron Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Real-World Data, and Real-World Evidence.


  Flatiron Health''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 13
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
    discoverability: 48.2
    operational_transparency: 23.8
  previous_composite: 15.2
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
screenshot: https://apis.io/screenshots/flatiron-health/flatiron-health-2026-07-25T214721.png
security:
- kind: domain-security
  name: Flatiron Health Domain Security
  slug: flatiron-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flatiron-health
tags:
- Company
- Healthcare
- Oncology
- Real-World Data
- Real-World Evidence
- Clinical Trials
- Life Sciences
- Electronic Health Records
- Clinical Research
website: https://flatiron.com
---
