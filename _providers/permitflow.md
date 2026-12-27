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
- group: auth
  href: https://artifacts.apis.io/permitflow/security/permitflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/permitflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/permitflow/security/permitflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permitflow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/permitflow/well-known/permitflow-security.txt
  title: ''
  type: Security
  url: well-known/permitflow-security.txt
- group: auth
  href: https://artifacts.apis.io/permitflow/well-known/permitflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/permitflow-security.txt
- group: agent
  href: https://artifacts.apis.io/permitflow/well-known/permitflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/permitflow-well-known.yml
- group: agent
  href: https://artifacts.apis.io/permitflow/llms/permitflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/permitflow-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.permitflow.com/category/news
- group: operate
  title: ''
  type: Support
  url: https://www.permitflow.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.permitflow.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.permitflow.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.permitflow.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PermitFlow
- group: company
  title: ''
  type: Website
  url: https://www.permitflow.com/
- group: commercial
  href: https://artifacts.apis.io/permitflow/terms/permitflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/permitflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/permitflow/privacy/permitflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/permitflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/permitflow/eligibility/permitflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/permitflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/permitflow/ai-preferences/permitflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/permitflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/permitflow/data-license/permitflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/permitflow-data-license.yml
created: '2026-07-17'
description: PermitFlow is an AI-powered construction permitting platform that simplifies permit preparation, submission, and tracking nationwide for contractors, home builders, commercial contractors, architects, developers, and home-services businesses. The product handles permitting paperwork across municipalities with AI agents for intake, research, submission, coordination, and issuance, and covers permit management, inspections and closeouts, and license and registration management. Backed by Accel, Felicis, and Initialized Capital, PermitFlow operates an internal product API (api.permitflow.com) and web application (app.permitflow.com) but does not currently publish a public developer API, OpenAPI, or developer portal.
image: https://cdn.prod.website-files.com/68a6cde46b14dd9b96588a82/68b85c2ef1faab2744a8d68b_og-image.jpg
layout: provider
modified: '2026-07-20'
name: PermitFlow
nav: Providers
network: true
overview: 'PermitFlow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Permitting, Government, and Compliance.


  PermitFlow''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 13.3
      score: 20.3
      weight: 0.15
    base: 15.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.23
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
    operational_transparency: 14.3
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/permitflow/permitflow-2026-09-02T151101.png
security:
- kind: domain-security
  name: PermitFlow Domain Security
  slug: permitflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PermitFlow Vulnerability Disclosure
  slug: permitflow-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: permitflow
tags:
- Company
- Construction
- Permitting
- Government
- Compliance
- Real Estate
- Construction Technology
- Artificial Intelligence
website: https://www.permitflow.com/
---
