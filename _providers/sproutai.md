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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://sprout.ai/
- group: other
  title: ''
  type: Platform
  url: https://sprout.ai/platform/
- group: company
  title: ''
  type: Blog
  url: https://sprout.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://sprout.ai/feed/
- group: operate
  title: ''
  type: Support
  url: https://sprout.ai/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprout.ai/privacy-policy/
- group: auth
  title: ''
  type: DataSecurity
  url: https://sprout.ai/data-privacy-security/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sproutai/
- group: auth
  href: https://artifacts.apis.io/sproutai/well-known/sproutai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sproutai-security.txt
- group: agent
  href: https://artifacts.apis.io/sproutai/well-known/sproutai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sproutai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sproutai/security/sproutai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sproutai-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://sprout.ai/security-policy/
- group: auth
  href: https://artifacts.apis.io/sproutai/security/sproutai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sproutai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sproutai/security/sproutai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sproutai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sprout.ai/data-privacy-security/
- group: design
  href: https://artifacts.apis.io/sproutai/conformance/sproutai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sproutai-conformance.yml
- group: other
  href: https://artifacts.apis.io/sproutai/privacy/sproutai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sproutai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sproutai/compliance/sproutai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sproutai-compliance.yml
created: '2026-07-17'
description: Sprout.ai is an AI-powered insurance claims automation platform (InsurTech) that eliminates manual work in claims processing — automating routine claim decisions while equipping handlers with smart tooling. Its layer combines document intelligence (extracting and structuring data from claims documents, reports and photos), policy validation against coverage terms, fraud and anomaly detection, and end-to-end claims resolution across Health, Life & Disability, Motor & Auto, Home & Property, and Commercial lines of business. Sprout.ai sells to insurers and enterprise partners rather than through a self-service developer program, so there is no public API, developer portal, or SDK; this profile captures the company's identity and its published security, privacy, and compliance posture.
image: https://sprout.ai/wp-content/uploads/2025/09/Master-View.png
layout: provider
modified: '2026-07-21'
name: Sprout.ai
nav: Providers
network: true
overview: 'Sprout.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Claims Automation, and Artificial Intelligence.


  Sprout.ai''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 16.6
      score: 23.1
      weight: 0.15
    base: 16.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sproutai/sproutai-2026-09-02T160624.png
security:
- kind: domain-security
  name: Sprout.ai Domain Security
  slug: sproutai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sprout.ai Vulnerability Disclosure
  slug: sproutai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sprout.ai Trust Center
  slug: sproutai-trust-center
  summary_line: ISO 27001, ISO 27018, SOC 2 (SSAE 16), PCI DSS, FedRAMP, HIPAA
slug: sproutai
tags:
- Company
- Insurance
- Insurtech
- Claims Automation
- Artificial Intelligence
- Document Intelligence
- Fraud Prevention
- Machine Learning
website: https://sprout.ai/
---
