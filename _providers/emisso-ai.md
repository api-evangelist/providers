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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://connect.emisso.ai/api
  baseurl_source: declared
  description: Unified API for enterprise systems, providing tools for banks, tax authorities, payroll and invoicing.
  name: Emisso API
  slug: emisso-api
artifact_total: 4
asyncapis:
- description: ''
  name: Emisso Ai Webhooks
  slug: emisso-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/emisso-ai/vocabulary/emisso-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emisso-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/emisso-ai/asyncapi/emisso-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/emisso-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/emisso-ai/changelog/emisso-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/emisso-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/emisso-ai/authentication/emisso-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emisso-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/emisso-ai/lifecycle/emisso-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/emisso-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emisso-ai/lifecycle/emisso-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/emisso-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/emisso-ai/conformance/emisso-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emisso-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emisso-ai/llms/emisso-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emisso-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/emisso-ai/well-known/emisso-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emisso-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/emisso-ai/hosts/emisso-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emisso-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/emisso-ai/vendors/emisso-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emisso-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/emisso-ai/packages/emisso-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/emisso-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/emisso-ai/packages/emisso-ai-packages.yml
  title: ''
  type: Packages
  url: packages/emisso-ai-packages.yml
- group: start
  title: ''
  type: Login
  url: https://connect.emisso.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://connect.emisso.ai/docs/changelog
- group: auth
  href: https://artifacts.apis.io/emisso-ai/security/emisso-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emisso-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emisso.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.emisso.ai/es/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.emisso.ai/es/docs
- group: docs
  title: ''
  type: APIReference
  url: https://connect.emisso.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.emisso.ai/es/deploy
- group: operate
  title: ''
  type: Support
  url: https://www.emisso.ai/es/contact
- group: company
  title: ''
  type: Blog
  url: https://www.emisso.ai/es/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emisso.ai/es/seguridad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emisso.ai/es/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emisso.ai/es/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://emisso.ai/openapi.json
  - status: null
    url: https://www.emisso.ai/openapi.json
  - status: 401
    url: https://connect.emisso.ai/mcp
  - status: 200
    url: https://emisso.ai/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Emisso provides a platform to connect your software or agent to enterprise systems via a unified API. It supports integration with tax authorities, banks, payroll services, and electronic invoicing (DTE) through a single REST API and MCP tools, handling credential management, synchronizations, and portal changes. The service aims to simplify complex enterprise connectivity for developers.
image: https://www.emisso.ai/social/emisso-connect-og-2026-09-v2.png
layout: provider
modified: '2026-11-06'
name: Emisso
nav: Providers
network: true
overview: 'Emisso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Fintech, and Automation.


  The Emisso catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Emisso''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 19 more developer resources.'
random_paper: 23
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 40.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 33.3
    catalog_earned_first_party: 0.0
    catalog_gap: 81.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 8.3
    contract_quality: 45.6
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Emisso Authentication
  slug: emisso-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emisso Domain Security
  slug: emisso-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: emisso-ai
tags:
- Company
- Integration
- Fintech
- Automation
website: https://www.emisso.ai/
---
