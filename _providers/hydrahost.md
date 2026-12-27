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
    error_semantics: derived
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Brokkr REST API provisions, terminates, and manages Hydra Host GPU fleets programmatically across every data center and OEM hardware stack, and exposes real-time GPU inventory. Observed live: uri-'
  name: Brokkr API
  slug: brokkr-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hydrahost/security/hydrahost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrahost-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hydrahost/security/hydrahost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hydrahost-trust-center.yml
- group: design
  href: https://artifacts.apis.io/hydrahost/lifecycle/hydrahost-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydrahost-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hydrahost.com/
- group: design
  href: https://artifacts.apis.io/hydrahost/errors/hydrahost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hydrahost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hydrahost/conventions/hydrahost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hydrahost-conventions.yml
- group: agent
  href: https://artifacts.apis.io/hydrahost/llms/hydrahost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrahost-llms.txt
- group: company
  title: ''
  type: Website
  url: https://hydrahost.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.hydrahost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hydrahost.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hydrahost.com/docs/brokkr-api-overview
- group: company
  title: ''
  type: Blog
  url: https://hydrahost.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hydrahost.com/calculator/
- group: start
  title: ''
  type: SignUp
  url: https://brokkr.hydrahost.com/login
- group: start
  title: ''
  type: Login
  url: https://brokkr.hydrahost.com/login
- group: operate
  title: ''
  type: Support
  url: https://hydrahost.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydrahost.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydrahost.com/legal/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hydra-host
- group: commercial
  href: https://artifacts.apis.io/hydrahost/terms/hydrahost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hydrahost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hydrahost/privacy/hydrahost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydrahost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hydrahost/compliance/hydrahost-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hydrahost-compliance.yml
- group: other
  href: https://artifacts.apis.io/hydrahost/eligibility/hydrahost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hydrahost-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hydrahost/ai-preferences/hydrahost-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hydrahost-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hydrahost/data-license/hydrahost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hydrahost-data-license.yml
created: '2026-07-17'
description: Hydra Host is a bare-metal GPU cloud provider that rents and sells dedicated NVIDIA GPU servers (B200, H200, RTX 4090 and more) with full root access across 40+ global data centers for AI training, inference, developer platforms, and neocloud infrastructure. Its Brokkr platform — marketed as the "AI Factory Operating System" — exposes a single REST API (base https://brokkr.hydrahost.com/api/v1) to provision, terminate, and manage GPU fleets programmatically across every data center and OEM hardware stack (Quanta, Lenovo, HPE, NVIDIA), with real-time inventory, interruptible/on-demand/reserved contract terms, and single-tenant, encrypted "Confidential Metal" compute.
image: https://hydrahost.com/images/large-og.jpg
layout: provider
modified: '2026-07-19'
name: Hydrahost
nav: Providers
network: true
overview: 'Hydrahost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GPU Cloud, Bare Metal, Artificial Intelligence, and Machine Learning.


  Hydrahost''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, support, and 19 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 25.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 25.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydrahost/hydrahost-2026-07-25T221820.png
security:
- kind: domain-security
  name: Hydrahost Domain Security
  slug: hydrahost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Hydrahost Trust Center
  slug: hydrahost-trust-center
  summary_line: trust center published
slug: hydrahost
tags:
- Company
- GPU Cloud
- Bare Metal
- Artificial Intelligence
- Machine Learning
- Cloud Infrastructure
- Compute
- Neocloud
website: https://hydrahost.com/
---
