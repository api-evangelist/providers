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
- group: other
  title: ''
  type: Whitepaper
  url: https://fundamental.tech/whitepaper.pdf
- group: auth
  href: https://artifacts.apis.io/fundamental-technologies/security/fundamental-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundamental-technologies-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fundamental-technologies/llms/fundamental-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundamental-technologies-llms.txt
- group: company
  title: ''
  type: Website
  url: https://fundamental.tech
- group: company
  title: ''
  type: Blog
  url: https://fundamental.tech/news
- group: operate
  title: ''
  type: Support
  url: https://fundamental.tech/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundamental.tech/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundamental.tech/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundamentalhq
- group: commercial
  href: https://artifacts.apis.io/fundamental-technologies/terms/fundamental-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fundamental-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fundamental-technologies/privacy/fundamental-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fundamental-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fundamental-technologies/eligibility/fundamental-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fundamental-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fundamental-technologies/ai-preferences/fundamental-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fundamental-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fundamental-technologies/data-license/fundamental-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fundamental-technologies-data-license.yml
created: '2026-07-17'
description: Fundamental Technologies Inc. (Fundamental) is an AI company building foundation models for predictive decision-making across enterprises and governments. Its flagship product, NEXUS, is a large tabular model pre-trained on billions of real-world enterprise tables and designed to capture the complex, non-linear feature interactions in structured data that large language models handle poorly. NEXUS is positioned to be deployed "with just one line of code" with a deep AWS integration and confidential-computing privacy controls. Founded by DeepMind alumni and led by serial entrepreneurs, the company raised a $255M Series A in February 2026 and is surfaced in the API Evangelist network as a Battery Ventures portfolio company. As of this profile it publishes a marketing and research presence at fundamental.tech but no public developer API, documentation, or SDKs.
image: https://framerusercontent.com/images/hzCqz89SHakS26kFwNsgLq33bE.png
layout: provider
modified: '2026-07-19'
name: Fundamental Technologies
nav: Providers
network: true
overview: 'Fundamental Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Predictive Analytics, and Foundation Models.


  Fundamental Technologies'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 17.9
      score: 12.1
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundamental-technologies/fundamental-technologies-2026-07-25T215308.png
security:
- kind: domain-security
  name: Fundamental Technologies Domain Security
  slug: fundamental-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fundamental-technologies
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Predictive Analytics
- Foundation Models
- Tabular Data
- Data Science
- Enterprise
website: https://fundamental.tech
---
