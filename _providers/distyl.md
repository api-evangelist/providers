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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.distyl.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.distyl.ai/blog/all
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.distyl.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.distyl.ai/terms
- group: agent
  href: https://artifacts.apis.io/distyl/llms/distyl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distyl-llms.txt
- group: design
  href: https://artifacts.apis.io/distyl/conformance/distyl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/distyl-conformance.yml
- group: auth
  href: https://artifacts.apis.io/distyl/conformance/distyl-conformance.yml
  title: ''
  type: Compliance
  url: conformance/distyl-conformance.yml
- group: auth
  href: https://artifacts.apis.io/distyl/security/distyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distyl-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/distyl/terms/distyl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/distyl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/distyl/privacy/distyl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/distyl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/distyl/eligibility/distyl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/distyl-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/distyl/data-license/distyl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/distyl-data-license.yml
created: '2026-07-17'
description: Distyl is an applied-AI company architecting the AI-native enterprise. Rather than layering automation onto broken processes, Distyl reimagines enterprise operations from the ground up with AI at the core, partnering with Fortune 500 organizations across Telecom, Healthcare, Manufacturing, Insurance, Retail, and Financial Services to design and operationalize AI transformations and deploy production-grade agentic AI systems in weeks. Its product suite includes Weave, Distillery, Context Mesh, Context Views, Journey, Personalization, and Apprentice. Founded by operators and researchers from Palantir, CIA, OpenAI, Google DeepMind, Tesla, NASA, Stanford, and MIT, and backed by Coatue, OpenAI, Lightspeed, Microsoft, and Khosla Ventures. Distyl is a services/platform company with no public developer API; this profile captures its published web surface. Distyl is SOC 2 certified and GDPR compliant.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/distyl.png
layout: provider
modified: '2026-07-18'
name: Distyl
nav: Providers
network: true
overview: 'Distyl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise AI, AI Agents, and Machine Learning.


  Distyl''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/distyl/distyl-2026-10-11T185102.png
security:
- kind: domain-security
  name: Distyl Domain Security
  slug: distyl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: distyl
tags:
- Company
- Artificial Intelligence
- Enterprise AI
- AI Agents
- Machine Learning
- Healthcare
- Financial Services
- Telecommunications
website: https://www.distyl.ai/
---
