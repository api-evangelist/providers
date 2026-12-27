---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/runharbor/plans/runharbor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runharbor-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/runharbor/security/runharbor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runharbor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runharbor.com/
- group: company
  title: ''
  type: Blog
  url: https://runharbor.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://runharbor.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runharbor.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runharbor
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/runharbor
- group: auth
  href: https://artifacts.apis.io/runharbor/well-known/runharbor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runharbor-security.txt
- group: agent
  href: https://artifacts.apis.io/runharbor/well-known/runharbor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runharbor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/runharbor/security/runharbor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runharbor-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://runharbor.com/security
- group: auth
  href: https://artifacts.apis.io/runharbor/security/runharbor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runharbor-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://runharbor.com/security
- group: design
  href: https://artifacts.apis.io/runharbor/conformance/runharbor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runharbor-conformance.yml
- group: other
  href: https://artifacts.apis.io/runharbor/privacy/runharbor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runharbor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runharbor/compliance/runharbor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/runharbor-compliance.yml
created: '2026-07-17'
description: Harbor (Runharbor) is an AI-native contract research organization (CRO) and eClinical data management platform for clinical trials. Its software automates the core clinical-trial data lifecycle — study build, electronic data capture (eCRF/ePRO), source-document extraction, query generation, risk-based remote monitoring, electronic signature, and database lock — using AI to cut manual data entry and accelerate regulatory submissions. The platform is designed for 21 CFR Part 11, HIPAA, and ICH E6 (GCP) compliance, with per-trial database isolation and zero standing access to client data. Harbor is offered both as software (Magic Build, Magic Capture, Magic Monitor) and as full-service trial execution for sponsors and CROs. Founded in 2025 in San Francisco and backed by Y Combinator (Spring 2026), Google Cloud, and the NVIDIA Inception Program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runharbor.png
layout: provider
modified: '2026-07-21'
name: Runharbor
nav: Providers
network: true
overview: 'Runharbor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Contract Research Organization, and Electronic Data Capture.


  Runharbor''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Runharbor Plans Pricing
  plan_count: 3
  slug: runharbor-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 24.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/runharbor/runharbor-2026-09-02T154207.png
security:
- kind: domain-security
  name: Runharbor Domain Security
  slug: runharbor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Runharbor Vulnerability Disclosure
  slug: runharbor-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Runharbor Trust Center
  slug: runharbor-trust-center
  summary_line: 21 CFR Part 11, HIPAA, ICH E6 (GCP), ISPE GAMP 5, ISO 13485
slug: runharbor
tags:
- Company
- Clinical Trials
- Healthcare
- Contract Research Organization
- Electronic Data Capture
- Life Sciences
- Compliance
- Artificial Intelligence
- E Clinical
website: https://runharbor.com/
---
