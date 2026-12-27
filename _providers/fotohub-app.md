---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FOTOhub Agentic Access
  operation_count: 8
  slug: fotohub-app-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: API providing health and status information for FOTOhub services.
  name: Status API
  slug: status-api
artifact_total: 9
asyncapis:
- description: ''
  name: Fotohub App Webhooks
  slug: fotohub-app-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fotohub-app/agentic-access/fotohub-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fotohub-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fotohub-app/rate-limits/fotohub-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fotohub-app-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/rules/fotohub-app-rules.yml
  title: ''
  type: Spectral
  url: rules/fotohub-app-rules.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/json-ld/fotohub-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fotohub-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/fotohub-app/vocabulary/fotohub-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fotohub-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/asyncapi/fotohub-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fotohub-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/data-model/fotohub-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fotohub-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/fotohub-app/cli/fotohub-app-cli.yml
  title: ''
  type: CLI
  url: cli/fotohub-app-cli.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/conventions/fotohub-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fotohub-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/conventions/fotohub-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fotohub-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fotohub-app/security/fotohub-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fotohub-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fotohub-app/authentication/fotohub-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fotohub-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/errors/fotohub-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fotohub-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fotohub-app/conformance/fotohub-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fotohub-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fotohub-app/llms/fotohub-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fotohub-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/fotohub-app/well-known/fotohub-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fotohub-app-security.txt
- group: agent
  href: https://artifacts.apis.io/fotohub-app/well-known/fotohub-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fotohub-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fotohub-app/hosts/fotohub-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fotohub-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fotohub-app/vendors/fotohub-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fotohub-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/fotohub-app/packages/fotohub-app-packages.yml
  title: ''
  type: SDKs
  url: packages/fotohub-app-packages.yml
- group: build
  href: https://artifacts.apis.io/fotohub-app/packages/fotohub-app-packages.yml
  title: ''
  type: Packages
  url: packages/fotohub-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fotohub.app/terms
- group: operate
  title: ''
  type: Support
  url: https://fotohub.app/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fotohub.app
- group: start
  title: ''
  type: SignUp
  url: https://fotohub.app/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fotohub.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fotohub.app/fh/guide/plans-and-credits
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fotohubapp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fotohub.app/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://fotohub.app/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://fotohub.app/fh/guide/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fotohub.app/
- group: auth
  href: https://artifacts.apis.io/fotohub-app/security/fotohub-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fotohub-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fotohub-app/security/fotohub-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fotohub-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fotohub.app/
created: '2026-11-08'
description: FOTOhub is an AI-powered multimedia platform offering image, video, audio, and 3D generation. With 226 AI models and 87 studio apps, users can create content using a unified credits wallet, enjoy a free tier of 50 credits per month, and retain full commercial rights to outputs. The service emphasizes privacy, not training on user data, and provides extensive documentation for developers.
image: https://fotohub.app/og-image.jpg
jsonld:
- class_count: 2
  name: Fotohub App Context
  property_count: 6
  slug: fotohub-app-context
layout: provider
modified: '2026-11-08'
name: FOTOhub
nav: Providers
network: true
overview: 'FOTOhub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Multimedia, Image Generation, Video Generation, and Audio Generation.


  The FOTOhub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FOTOhub''s developer surface includes CLI, authentication, support, signup flow, pricing, changelog, getting-started guide, and 28 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 15
  name: FOTOhub Rate Limits
  slug: fotohub-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: FOTOhub API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: fotohub-app-rules
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    base: 49.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 45.5
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fotohub-app/fotohub-app-2026-12-08T210549.png
security:
- kind: authentication
  name: FOTOhub Authentication
  slug: fotohub-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FOTOhub Domain Security
  slug: fotohub-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FOTOhub Vulnerability Disclosure
  slug: fotohub-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fotohub-app
tags:
- Artificial Intelligence
- Multimedia
- Image Generation
- Video Generation
- Audio Generation
- 3D
- Platform
website: https://fotohub.app/
---
