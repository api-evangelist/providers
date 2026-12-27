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
  url: https://www.aizon.ai
- group: company
  title: ''
  type: Blog
  url: https://www.aizon.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.aizon.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.aizon.ai/book-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aizon.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.aizon.ai/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.aizon.ai/trust-center
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aizon/
- group: agent
  href: https://artifacts.apis.io/aizon/llms/aizon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aizon-llms.txt
- group: auth
  href: https://artifacts.apis.io/aizon/security/aizon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aizon-trust-center.yml
- group: design
  href: https://artifacts.apis.io/aizon/conformance/aizon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aizon-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aizon/security/aizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aizon-domain-security.yml
- group: other
  href: https://artifacts.apis.io/aizon/privacy/aizon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aizon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aizon/compliance/aizon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aizon-compliance.yml
created: '2026-07-17'
description: 'Aizon is a B2B SaaS manufacturing-intelligence platform for GxP pharmaceutical manufacturers and CDMOs. It turns process data into AI-driven recommendations to increase yield, reduce deviations, and prevent batch loss without replacing existing MES, LIMS, ERP, or historian systems. The platform spans four connected products: Aizon Execute (intelligent electronic batch records), Aizon Unify (a GxP manufacturing data platform / lakehouse), Aizon Predict (operationalized ML for yield optimization, CPV, and predictive quality), and Aizon Agentic Studio (a natural-language application and dashboard builder). Aizon runs single-tenant on AWS with ALCOA++ data integrity, 21 CFR Part 11 e-signatures, and a GxP model lifecycle, and exposes a RESTful API to customers. Offices in San Francisco, USA and Barcelona, Spain.'
image: https://cdn.prod.website-files.com/66059e0331df02f19a296791/69b1436247ee4599e097fe41_AAAs%20logo%20-%20app%20image%20(4)%201.png
layout: provider
modified: '2026-07-17'
name: Aizon
nav: Providers
network: true
overview: 'Aizon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceutical Manufacturing, Life Sciences, Artificial Intelligence, and Machine Learning.


  Aizon''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: nis2
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aizon/aizon-2026-07-25T195458.png
security:
- kind: domain-security
  name: Aizon Domain Security
  slug: aizon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Aizon Trust Center
  slug: aizon-trust-center
  summary_line: ISO 9001, ISO 27001, ISO 27017, SOC 2
slug: aizon
tags:
- Company
- Pharmaceutical Manufacturing
- Life Sciences
- Artificial Intelligence
- Machine Learning
- Manufacturing Intelligence
- GxP
- Data Platform
- Quality
website: https://www.aizon.ai
---
