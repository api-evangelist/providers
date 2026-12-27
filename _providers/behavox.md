---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://behavox.com/digital-employees
- group: commercial
  href: https://artifacts.apis.io/behavox/plans/behavox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/behavox-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://behavox.com/news
- group: company
  title: ''
  type: Website
  url: https://behavox.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://behavox.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://behavox.com/terms
- group: operate
  title: ''
  type: Support
  url: https://behavox.com/contact
- group: auth
  title: ''
  type: Security
  url: https://behavox.com/security-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://behavox.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/behavox/security/behavox-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/behavox-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/behavox/security/behavox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/behavox-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/behavox/security/behavox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/behavox-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/behavox/conformance/behavox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/behavox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/behavox/llms/behavox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/behavox-llms.txt
- group: other
  href: https://artifacts.apis.io/behavox/privacy/behavox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/behavox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/behavox/compliance/behavox-compliance.yml
  title: ''
  type: Attestations
  url: compliance/behavox-compliance.yml
created: '2026-07-17'
description: Behavox is an AI-native compliance and conduct-surveillance software company serving the world's leading financial institutions and regulated enterprises. Its Unified AI Controls Platform spans directive, preventive, detective, and corrective controls — including Quantum (voice and text communication surveillance across 50+ languages and 150+ channels), Polaris (trade surveillance), Falcon (insider-threat and human-risk detection), Compass (conflicts of interest and personal account dealing), Atlas (control-room enforcement), Pathfinder (regulatory-change-to-policy), Intelligent Archive, Digital Employees, and Mosaic front-office revenue intelligence. Behavox is backed by Index Ventures and the SoftBank Vision Fund. The company sells directly to enterprise financial-services customers and does not publish a public developer portal, API documentation, or SDKs.
image: https://www.behavox.com/icon.png
layout: provider
modified: '2026-10-06'
name: Behavox
nav: Providers
network: true
overview: 'Behavox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, RegTech, and Artificial Intelligence.


  Behavox''s developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: Behavox Plans Pricing
  plan_count: 0
  slug: behavox-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 19.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/behavox/behavox-2026-07-25T202654.png
security:
- kind: domain-security
  name: Behavox Domain Security
  slug: behavox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Behavox Vulnerability Disclosure
  slug: behavox-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Behavox Trust Center
  slug: behavox-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001, ISO/IEC 42001:2023, FedRAMP (Google Cloud authorized platform), GDPR, CCPA, DORA
slug: behavox
tags:
- Company
- Fintech
- Compliance
- RegTech
- Artificial Intelligence
- Financial Services
- Security
- Trade Surveillance
website: https://behavox.com
---
