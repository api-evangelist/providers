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
- group: auth
  href: https://artifacts.apis.io/bayesian-health/security/bayesian-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayesian-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bayesianhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.bayesianhealth.com/about
- group: other
  title: ''
  type: Platform
  url: https://www.bayesianhealth.com/platform
- group: company
  title: ''
  type: Blog
  url: https://www.bayesianhealth.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.bayesianhealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bayesianhealth.com/legal-pages/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bayesianhealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bayesian-health
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/bayesianhealth
- group: other
  href: https://artifacts.apis.io/bayesian-health/privacy/bayesian-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bayesian-health-privacy-policy.yml
created: '2026-07-17'
description: Bayesian Health is a real-time clinical intelligence company whose adaptive AI platform monitors hospitalized patients continuously inside the electronic health record, surfacing only the patients who need attention and giving clinicians evidence-based guidance to act. Its flagship Targeted Real-Time Early Warning System (TREWS) reads full patient charts — labs, vitals, and clinical notes — to detect sepsis and other deterioration hours earlier while cutting alert volume, and in May 2026 became the first-ever FDA-cleared continuous AI sepsis monitor. Founded by Johns Hopkins professor Suchi Saria, the company deploys through direct EHR partnerships with Epic and Cerner rather than a public developer API, and is backed by a16z.
image: https://framerusercontent.com/images/4rMdUmG0MtMBv3f5fYnSWPCQefA.png
layout: provider
modified: '2026-07-18'
name: Bayesian Health
nav: Providers
network: true
overview: 'Bayesian Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Clinical AI, and Artificial Intelligence.


  Bayesian Health''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayesian-health/bayesian-health-2026-07-25T202447.png
security:
- kind: domain-security
  name: Bayesian Health Domain Security
  slug: bayesian-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bayesian-health
tags:
- Company
- Health
- Healthcare
- Clinical AI
- Artificial Intelligence
- Machine Learning
- Sepsis
- Patient Monitoring
- Clinical Decision Support
- Electronic Health Records
- FHIR
- Interoperability
website: https://www.bayesianhealth.com/
---
