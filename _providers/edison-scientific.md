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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://edisonscientific.com
- group: company
  title: ''
  type: Blog
  url: https://edisonscientific.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edisonscientific.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edisonscientific.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/edison-scientific/security/edison-scientific-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edison-scientific-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.edisonscientific.com/
- group: auth
  href: https://artifacts.apis.io/edison-scientific/security/edison-scientific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edison-scientific-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/edison-scientific/terms/edison-scientific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edison-scientific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edison-scientific/privacy/edison-scientific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edison-scientific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/edison-scientific/compliance/edison-scientific-compliance.yml
  title: ''
  type: Attestations
  url: compliance/edison-scientific-compliance.yml
- group: other
  href: https://artifacts.apis.io/edison-scientific/eligibility/edison-scientific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edison-scientific-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edison-scientific/data-license/edison-scientific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edison-scientific-data-license.yml
created: '2026-07-17'
description: Edison Scientific is an AI research company building Kosmos, an autonomous "AI Scientist" for R&D teams in drug discovery and biopharma. Kosmos reads scientific literature, analyzes experimental data, generates and tests hypotheses, and executes research workflows autonomously, collaborating with scientists through tools like Slack and Teams. The model-agnostic platform spans the drug development lifecycle from target identification through clinical development and filing, learning from proprietary organizational and scientific data. Edison Labs publishes open science research including the PaperQA line of multimodal deep research agents. The company is backed by Spark Capital and maintains an enterprise Trust Center with SOC 2 Type II and ISO 27001 posture. No public developer API is published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/edison-scientific.png
layout: provider
modified: '2026-07-19'
name: Edison Scientific
nav: Providers
network: true
overview: 'Edison Scientific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Biopharma, and Life Sciences.


  Edison Scientific''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edison-scientific/edison-scientific-2026-07-25T212857.png
security:
- kind: domain-security
  name: Edison Scientific Domain Security
  slug: edison-scientific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Edison Scientific Trust Center
  slug: edison-scientific-trust-center
  summary_line: SOC 2, ISO 27001
slug: edison-scientific
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Biopharma
- Life Sciences
- Research
- R&D
- Machine Learning
website: https://edisonscientific.com
---
