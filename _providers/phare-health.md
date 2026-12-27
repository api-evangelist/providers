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
  url: https://phare.health/
- group: company
  title: ''
  type: About
  url: https://phare.health/company/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/phare-r1-r37
- group: company
  title: ''
  type: LinkedIn
  url: https://uk.linkedin.com/company/phare-health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phare.health/privacy-notice/
- group: auth
  title: ''
  type: Compliance
  url: https://phare.health/
- group: auth
  href: https://artifacts.apis.io/phare-health/security/phare-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phare-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phare-health/security/phare-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phare-health-domain-security.yml
created: '2026-07-17'
description: Phare Health builds AI tools for healthcare revenue cycle management (RCM), focused on medical coding and clinical documentation improvement (CDI). Its platform analyzes complete electronic health records to generate accurate, compliant medical codes and to catch coding errors before bills are submitted. Products include Phare Audit (a pre-bill safety net that screens encounters for errors), Phare Autonomous (automated coding of simpler cases with explainability), and Phare Analytics (coding workflow and financial monitoring). The UK-founded, General Catalyst-backed company has been acquired by R1 and integrated into its R37 lab division. Phare Health operates as a closed B2B product and publishes no public developer API, documentation, SDK, or status page at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phare-health.png
layout: provider
modified: '2026-07-20'
name: Phare Health
nav: Providers
network: true
overview: Phare Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Coding, and Clinical Documentation.
random_paper: 3
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 12.1
      score: 6.1
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phare-health/phare-health-2026-09-02T151131.png
security:
- kind: domain-security
  name: Phare Health Domain Security
  slug: phare-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Phare Health Trust Center
  slug: phare-health-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: phare-health
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Coding
- Clinical Documentation
- Artificial Intelligence
- Health IT
website: https://phare.health/
---
