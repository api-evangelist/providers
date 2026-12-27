---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.getgarner.com/'', ''status'': 301, ''note'': ''declared website redirects to https://garnerhealth.com/ — a different registrable domain (getgarner.com -> garnerhealth.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Facilities API from Garner — 1 operation(s) for facilities.
  name: Garner Facilities API
  slug: garner-facilities-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Professionals API from Garner — 1 operation(s) for professionals.
  name: Garner Professionals API
  slug: garner-professionals-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Provider Annotations API from Garner — 1 operation(s) for provider annotations.
  name: Garner Provider Annotations API
  slug: garner-provider-annotations-api
- baseURL: https://api.getgarner.com
  baseurl_source: declared
  description: The Providers API from Garner — 1 operation(s) for providers.
  name: Garner Providers API
  slug: garner-providers-api
artifact_total: 13
collections:
- collection_type: open
  name: Garner Health Facilities API
  slug: open-garner-facilities-api
- collection_type: open
  name: Garner Health Facilities Professionals API
  slug: open-garner-professionals-api
- collection_type: open
  name: Garner Health Facilities Provider Annotations API
  slug: open-garner-provider-annotations-api
- collection_type: open
  name: Garner Health Facilities Providers API
  slug: open-garner-providers-api
common:
- group: other
  href: https://artifacts.apis.io/garner/overlays/garner-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/garner-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.getgarner.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://garnerhealth.redoc.ly
- group: docs
  title: ''
  type: Documentation
  url: https://garnerhealth.redoc.ly
- group: docs
  title: ''
  type: APIReference
  url: https://garnerhealth.redoc.ly
- group: auth
  href: https://artifacts.apis.io/garner/authentication/garner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/garner-authentication.yml
- group: agent
  href: https://artifacts.apis.io/garner/mcp/garner-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/garner-mcp.yml
- group: agent
  href: https://artifacts.apis.io/garner/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/garner/llms/garner-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/garner-llms.txt
- group: auth
  href: https://artifacts.apis.io/garner/security/garner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/garner-domain-security.yml
- group: design
  href: https://artifacts.apis.io/garner/conformance/garner-conformance.yml
  title: ''
  type: Conformance
  url: conformance/garner-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getgarner.com/news/garner-completes-soc-2-type-ii-certification
- group: design
  href: https://artifacts.apis.io/garner/lifecycle/garner-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/garner-lifecycle.yml
- group: company
  title: ''
  type: Blog
  url: https://garnerhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://garnerhealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://garnerhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://garnerhealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/garner/terms/garner-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/garner-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/garner/privacy/garner-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/garner-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/garner/compliance/garner-compliance.yml
  title: ''
  type: Attestations
  url: compliance/garner-compliance.yml
- group: other
  href: https://artifacts.apis.io/garner/eligibility/garner-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/garner-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/garner/ai-preferences/garner-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/garner-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/garner/data-license/garner-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/garner-data-license.yml
created: '2026-07-17'
description: Garner Health is a healthcare technology company that helps members find high-quality, in-network doctors while helping employers, advisors, health plans, and providers improve care quality and lower costs. Garner analyzes more than 60 billion de-identified medical records from 320M+ patients and applies 550+ specialty-specific quality and efficiency metrics across 80+ specialties to identify Top Providers, delivered as an employer-funded benefit layered on top of existing insurance and as the Garner DataPro provider-recommendation data service. The Garner Health API (v1.x, OpenAPI 3.0.3) exposes ranked provider search, professional and facility directory detail, and provider-record annotation, authenticated with OAuth 2.0 client-credentials tokens.
image: https://cdn.prod.website-files.com/6994c8f92ae6b0d756f5e541/69b15a86b59f244f1a4d372e_Open%20graph%20img.png
layout: provider
modified: '2026-07-19'
name: Garner
nav: Providers
network: true
overview: 'Garner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Facilities API, Professionals API, Provider Annotations API, and 1 more. Tagged areas include Company, Health Tech, Healthcare, Provider Data, and Care Navigation.


  The Garner catalog on APIs.io includes 1 Spectral governance ruleset.


  Garner''s developer surface includes documentation, API reference, authentication, engineering blog, support, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Garner API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 1
  slug: garner-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 16.6
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.87
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 55.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 42.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/garner/garner-2026-07-25T215448.png
security:
- kind: authentication
  name: Garner Authentication
  slug: garner-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Garner Domain Security
  slug: garner-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Directory lookup and accuracy annotation
  slug: garner-directory-lookup-and-annotate
  url: https://artifacts.apis.io/garner/skills/garner-directory-lookup-and-annotate.md
- name: Find top providers near a member
  slug: garner-find-top-providers
  url: https://artifacts.apis.io/garner/skills/garner-find-top-providers.md
slug: garner
tags:
- Company
- Health Tech
- Healthcare
- Provider Data
- Care Navigation
- Health Insurance
- Claims Analytics
- Provider Search
- Doctor Quality
website: https://www.getgarner.com/
---
