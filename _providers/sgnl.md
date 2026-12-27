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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST/JSON access-evaluation API. Evaluate whether a principal may perform actions on assets in context, search accessible assets or authorized principals, query the directory, and route provider hooks
  name: SGNL Public API v2 (Access Service)
  slug: sgnl-public-api-v2-access-service
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://sgnl.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sgnl.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sgnl.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sgnl.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.sgnl.ai/
- group: company
  title: ''
  type: Blog
  url: https://sgnl.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SGNL-ai
- group: start
  title: ''
  type: SignUp
  url: https://sgnl.ai/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sgnl.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sgnl.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/sgnl/authentication/sgnl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sgnl-authentication.yml
- group: design
  href: https://artifacts.apis.io/sgnl/conventions/sgnl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sgnl-conventions.yml
- group: design
  href: https://artifacts.apis.io/sgnl/conformance/sgnl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sgnl-conformance.yml
- group: design
  href: https://artifacts.apis.io/sgnl/data-model/sgnl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sgnl-data-model.yml
- group: design
  href: https://artifacts.apis.io/sgnl/lifecycle/sgnl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sgnl-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/sgnl/packages/sgnl-packages.yml
  title: ''
  type: Packages
  url: packages/sgnl-packages.yml
- group: build
  href: https://artifacts.apis.io/sgnl/packages/sgnl-packages.yml
  title: ''
  type: SDKs
  url: packages/sgnl-packages.yml
- group: agent
  href: https://artifacts.apis.io/sgnl/mcp/sgnl-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sgnl-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sgnl/llms/sgnl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sgnl-llms.txt
- group: agent
  href: https://artifacts.apis.io/sgnl/well-known/sgnl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sgnl-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sgnl/security/sgnl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sgnl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sgnl/security/sgnl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sgnl-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://sgnl.ai/responsible-disclosure/
created: '2026-07-17'
description: SGNL is a continuous identity and authorization platform that eliminates standing privilege and makes real-time, context-aware access decisions for both human users and AI agents. It sits at the center of an enterprise IAM architecture, dynamically adapting permissions as conditions change and revoking sessions in real time. SGNL is built on the OpenID Shared Signals Framework (SSF) and the Continuous Access Evaluation Profile (CAEP), ingesting context from identity providers, HR systems, and security tooling to enforce zero standing privilege across cloud and infrastructure. Its Public API v2 (Access Service) exposes REST/JSON access evaluation, asset and principal search, directory query, and provider-hook routing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sgnl.png
layout: provider
modified: '2026-07-21'
name: SGNL
nav: Providers
network: true
overview: 'SGNL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Authorization, and Identity and Access Management.


  SGNL''s developer surface includes documentation, API reference, support, engineering blog, signup flow, authentication, and 17 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 6.3
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 22.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sgnl/sgnl-2026-09-02T155047.png
security:
- kind: authentication
  name: SGNL Authentication
  slug: sgnl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SGNL Domain Security
  slug: sgnl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SGNL Vulnerability Disclosure
  slug: sgnl-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: sgnl
tags:
- Company
- Security
- Identity
- Authorization
- Identity and Access Management
- CAEP
- Shared Signals
- Zero Standing Privilege
website: https://sgnl.ai
---
