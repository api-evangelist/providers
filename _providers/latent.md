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
  url: https://latenthealth.com
- group: company
  title: ''
  type: About
  url: https://latenthealth.com/about
- group: other
  title: ''
  type: Platform
  url: https://latenthealth.com/platform
- group: company
  title: ''
  type: Blog
  url: https://latenthealth.com/blog
- group: company
  title: ''
  type: Press
  url: https://latenthealth.com/press
- group: company
  title: ''
  type: Partners
  url: https://latenthealth.com/partners
- group: company
  title: ''
  type: Careers
  url: https://latenthealth.com/careers
- group: operate
  title: ''
  type: Support
  url: https://latenthealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latenthealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latenthealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/latent-health
- group: auth
  href: https://artifacts.apis.io/latent/security/latent-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/latent-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.latenthealth.com/
- group: auth
  href: https://artifacts.apis.io/latent/security/latent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latent-domain-security.yml
- group: design
  href: https://artifacts.apis.io/latent/conformance/latent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latent/llms/latent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latent-llms.txt
- group: commercial
  href: https://artifacts.apis.io/latent/terms/latent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latent/privacy/latent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latent/compliance/latent-compliance.yml
  title: ''
  type: Attestations
  url: compliance/latent-compliance.yml
- group: other
  href: https://artifacts.apis.io/latent/eligibility/latent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latent/ai-preferences/latent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latent-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/latent/data-license/latent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latent-data-license.yml
created: '2026-07-17'
description: Latent (Latent Health) is an enterprise pharmacy intelligence platform for health systems, built around a clinical agentic engine that reads the chart, reasons over payer policy and drug labels, and acts inside the electronic health record. The platform spans four modules — Identify (care-gap identification, eligibility screening, site-of-care routing), Access (prior authorization, clinical review, appeals generation, benefit routing, payer outreach), Capture (340B eligibility auditing, leakage analytics, financial dashboards), and Engage (patient outreach, queue management, outcomes analytics). Latent is chart-native and EHR agnostic, integrating with Epic, Cerner and others, and is used by more than 45 health systems including Ochsner Health, MetroHealth, Yale New Haven Health, St. Luke's Health System and Henry Ford Health, serving over two million patients annually. Founded by Sriram Somasundaram and Rishabh Jain, the company has raised $80M from Spark Capital, Transformation
  Capital, McKesson Ventures, Conviction, General Catalyst and Y Combinator. Latent publishes no public developer API, documentation, or SDKs; its integration surface is delivered through EHR-native deployment with health-system customers, and its security posture is published on a Vanta-hosted trust center with HIPAA-compliant data handling.
image: https://cdn.prod.website-files.com/68114bc2c53c94882188a30e/68114bc2c53c94882188a355_Logo.svg
layout: provider
modified: '2026-07-19'
name: Latent
nav: Providers
network: true
overview: 'Latent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Systems, Pharmacy, and Prior Authorization.


  Latent''s developer surface includes engineering blog, support, and 20 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.8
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
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latent/latent-2026-07-25T224557.png
security:
- kind: domain-security
  name: Latent Domain Security
  slug: latent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Latent Trust Center
  slug: latent-trust-center
  summary_line: HIPAA
slug: latent
tags:
- Company
- Healthcare
- Health Systems
- Pharmacy
- Prior Authorization
- Medication Access
- Clinical AI
- 340B
- EHR Integration
- Artificial Intelligence
website: https://latenthealth.com
---
