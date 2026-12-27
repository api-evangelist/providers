---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: full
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for grovs platform providing deep linking, analytics, push and in‑app messaging.
  name: grovs API
  slug: grovs-api
- description: 'grovs API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: grovs API
  slug: grovs-io-api
artifact_total: 15
asyncapis:
- description: ''
  name: Grovs Io Webhooks
  slug: grovs-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/grovs-io/capabilities/grovs-io-capability-edges.yml
  title: grovs Business Capability Map
  type: CapabilityMap
  url: capabilities/grovs-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/grovs-io/plans/grovs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grovs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grovs-io/rules/grovs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/grovs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/grovs-io/json-ld/grovs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grovs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/grovs-io/vocabulary/grovs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grovs-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grovs-io/asyncapi/grovs-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grovs-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/grovs-io/data-model/grovs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grovs-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.grovs.io/trust
- group: auth
  href: https://artifacts.apis.io/grovs-io/authentication/grovs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grovs-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/grovs-io/conformance/grovs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grovs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grovs-io/llms/grovs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grovs-io-llms.txt
- group: other
  href: https://artifacts.apis.io/grovs-io/hosts/grovs-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grovs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/grovs-io/vendors/grovs-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grovs-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grovs.io/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.grovs.io/register
- group: auth
  title: ''
  type: Security
  url: https://www.grovs.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grovs.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/grovs-io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.grovs.io/docs/sdk/releases
- group: company
  title: ''
  type: Blog
  url: https://www.grovs.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.grovs.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.grovs.io/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.grovs.example.com/api/v1/...</span
- group: auth
  href: https://artifacts.apis.io/grovs-io/security/grovs-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grovs-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/grovs-io/security/grovs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grovs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grovs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.grovs.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.grovs.io/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/grovs-io/mcp
coverage:
  checked: '2026-11-10'
  detail: Docs provide API reference but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://docs.grovs.io/docs/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: grovs provides a self‑hosted deep‑linking, analytics, push and in‑app messaging platform. It lets developers run the full mobile journey on their own servers, offering deep links, deferred links, analytics, push notifications, in‑app messages, journeys, revenue tracking and CSV export, all under their own control. The SDK supports iOS, Android and web, with enterprise features like SSO (OIDC), SCIM, audit logs and customizable pricing tiers.
image: https://www.grovs.io/api/og?title=grovs+%E2%80%94+Self-hosted+deep+links%2C+analytics%2C+push+and+in-app+messaging&subtitle=From+the+first+click+to+the+hundredth+session%2C+on+your+servers.
json_schemas:
- name: GetSdkLinkLinkpathResponse
  property_count: 26
  slug: grovs-io-get-sdk-link-linkpath-response
- name: GetSdkMetricsForLinkLinkpathResponse
  property_count: 30
  slug: grovs-io-get-sdk-metrics-for-link-linkpath-response
- name: PostApiV1SdkGenerateLinkRequest
  property_count: 12
  slug: grovs-io-post-api-v1-sdk-generate-link-request
- name: PostRequest
  property_count: 12
  slug: grovs-io-post-request
- name: PostSdkGenerateLinkRequest
  property_count: 15
  slug: grovs-io-post-sdk-generate-link-request
- name: PostSdkServerSegmentsEstimateResponse
  property_count: 4
  slug: grovs-io-post-sdk-server-segments-estimate-response
jsonld:
- class_count: 23
  name: Grovs Io Context
  property_count: 89
  slug: grovs-io-context
layout: provider
modified: '2026-11-10'
name: grovs
nav: Providers
network: true
overview: 'grovs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Self-Hosted, Deep Linking, Analytics, Mobile, and Messaging.


  The grovs catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  grovs'' developer surface includes authentication, signup flow, changelog, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: grovs Plans Pricing
  plan_count: 4
  slug: grovs-io-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: grovs API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: grovs-io-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    base: 47.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.47
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grovs-io/grovs-io-2026-12-08T213428.png
security:
- kind: authentication
  name: grovs Authentication
  slug: grovs-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: grovs Domain Security
  slug: grovs-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: grovs Trust Center
  slug: grovs-io-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: grovs-io
tags:
- Self-Hosted
- Deep Linking
- Analytics
- Mobile
- Messaging
website: https://grovs.io/
---
