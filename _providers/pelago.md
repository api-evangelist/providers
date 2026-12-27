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
  url: https://www.pelagohealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.pelagohealth.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pelagohealth.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.pelagohealth.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://www.pelagohealth.com/company/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pelagohealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pelagohealth.com/privacy/
- group: auth
  href: https://artifacts.apis.io/pelago/conformance/pelago-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pelago-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pelago/security/pelago-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pelago-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pelago/security/pelago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelago-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pelago/llms/pelago-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pelago-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://help.pelagohealth.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PelagoHealth
- group: other
  href: https://artifacts.apis.io/pelago/privacy/pelago-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pelago-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pelago/compliance/pelago-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pelago-compliance.yml
created: '2026-07-17'
description: Pelago is a virtual-first digital clinic for substance use disorder, delivering personalized treatment for tobacco, alcohol, opioid, cannabis, and stimulant use. The platform combines digital cognitive behavioral tools, live clinical counseling, and medication-assisted treatment (PelagoRX) with same-day nationwide access. Pelago sells primarily to employers and health plans as a covered behavioral-health benefit, and also serves adolescents and members with co-occurring mental-health and chronic conditions. Formerly known as Quit Genius, the company is backed by Atomico and EQT Ventures. It publishes a public marketing and member-enrollment web presence but exposes no public developer API surface; this profile captures its identity, web properties, and published security/compliance posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pelago.png
layout: provider
modified: '2026-07-20'
name: Pelago
nav: Providers
network: true
overview: 'Pelago is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Behavioral Health, and Substance Use Disorder.


  Pelago''s developer surface includes engineering blog, pricing, signup flow, support, documentation, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 23.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/pelago/pelago-2026-09-02T150945.png
security:
- kind: domain-security
  name: Pelago Domain Security
  slug: pelago-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pelago Trust Center
  slug: pelago-trust-center
  summary_line: HITRUST, SOC 2, HIPAA, 42 CFR Part 2, CCPA, GDPR, LegitScript, The Joint Commission Gold Seal of Approval
slug: pelago
tags:
- Company
- Health
- Digital Health
- Behavioral Health
- Substance Use Disorder
- Telehealth
- Healthcare
- Artificial Intelligence
- Mental Health
- Substance Use
website: https://www.pelagohealth.com
---
