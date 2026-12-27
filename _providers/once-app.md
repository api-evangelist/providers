---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: ONCE Agentic Access
  operation_count: 40
  slug: once-app-agentic-access
  summary_line: 40 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Accounts API from ONCE — 1 operation(s) for accounts.
  name: ONCE Accounts API
  slug: once-app-accounts-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Agent Auth API from ONCE — 2 operation(s) for agent auth.
  name: ONCE Agent Auth API
  slug: once-app-agent-auth-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Audio API from ONCE — 2 operation(s) for audio.
  name: ONCE Audio API
  slug: once-app-audio-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Auth API from ONCE — 2 operation(s) for auth.
  name: ONCE Auth API
  slug: once-app-auth-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Cover Art API from ONCE — 1 operation(s) for cover art.
  name: ONCE Cover Art API
  slug: once-app-cover-art-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Credits API from ONCE — 1 operation(s) for credits.
  name: ONCE Credits API
  slug: once-app-credits-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Distribution Stores API from ONCE — 1 operation(s) for distribution stores.
  name: ONCE Distribution Stores API
  slug: once-app-distribution-stores-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Drafts API from ONCE — 1 operation(s) for drafts.
  name: ONCE Drafts API
  slug: once-app-drafts-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Files API from ONCE — 2 operation(s) for files.
  name: ONCE Files API
  slug: once-app-files-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Fraud API from ONCE — 1 operation(s) for fraud.
  name: ONCE Fraud API
  slug: once-app-fraud-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Language Script Codes API from ONCE — 1 operation(s) for language script codes.
  name: ONCE Language Script Codes API
  slug: once-app-language-script-codes-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Me API from ONCE — 3 operation(s) for me.
  name: ONCE Me API
  slug: once-app-me-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Metadata Rules API from ONCE — 1 operation(s) for metadata rules.
  name: ONCE Metadata Rules API
  slug: once-app-metadata-rules-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The ONCE REST API API from ONCE — 1 operation(s) for once rest api.
  name: ONCE ONCE REST API
  slug: once-app-once-rest-api-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Pricing API from ONCE — 1 operation(s) for pricing.
  name: ONCE Pricing API
  slug: once-app-pricing-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Release Schema API from ONCE — 1 operation(s) for release schema.
  name: ONCE Release Schema API
  slug: once-app-release-schema-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Releases API from ONCE — 9 operation(s) for releases.
  name: ONCE Releases API
  slug: once-app-releases-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Status API from ONCE — 1 operation(s) for status.
  name: ONCE Status API
  slug: once-app-status-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Uploads API from ONCE — 1 operation(s) for uploads.
  name: ONCE Uploads API
  slug: once-app-uploads-api
- baseURL: https://once.app/v1
  baseurl_source: declared
  description: The Webhooks API from ONCE — 2 operation(s) for webhooks.
  name: ONCE Webhooks API
  slug: once-app-webhooks-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/once-app/capabilities/once-app-capability-edges.yml
  title: ONCE Business Capability Map
  type: CapabilityMap
  url: capabilities/once-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/once-app/agentic-access/once-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/once-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/once-app/plans/once-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/once-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/once-app/rules/once-app-rules.yml
  title: ''
  type: Spectral
  url: rules/once-app-rules.yml
- group: design
  href: https://artifacts.apis.io/once-app/json-ld/once-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/once-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/once-app/vocabulary/once-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/once-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/once-app/data-model/once-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/once-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/once-app/authentication/once-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/once-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/once-app/errors/once-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/once-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/once-app/conformance/once-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/once-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/once-app/llms/once-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/once-app-llms.txt
- group: other
  href: https://artifacts.apis.io/once-app/a2a/once-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/once-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/once-app/mcp/once-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/once-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/once-app/well-known/once-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/once-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/once-app/hosts/once-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/once-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/once-app/vendors/once-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/once-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beta.once.app/terms
- group: operate
  title: ''
  type: Support
  url: https://once.app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://once.app/status
- group: start
  href: https://beta.once.app/signup
  title: ''
  type: SignUp
  url: https://beta.once.app/signup?utm_source=once.app&utm_medium=site&utm_campaign=navbar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beta.once.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://once.app/pricing
- group: other
  title: ''
  type: Leadership
  url: https://once.app/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.once.app
- group: company
  title: ''
  type: Blog
  url: https://once.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.once.app/user-guide/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.once.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.once.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/once-app/security/once-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/once-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://once.app/
created: '2026-11-19'
description: ONCE is a music distribution platform that enables artists to upload their tracks once and retain full ownership forever. It supports human, AI‑generated, and hybrid music, distributing to major services like Spotify and Apple Music. Artists pay a single fee per song with no subscription or revenue‑share model, aiming for fair compensation and ethical AI use.
image: https://once.app/og/home.png?v=3
json_schemas:
- name: DistributionStoresResponse
  property_count: 3
  slug: once-app-distribution-stores-response
- name: DraftRequest
  property_count: 8
  slug: once-app-draft-request
- name: FraudScoreRequest
  property_count: 1
  slug: once-app-fraud-score-request
- name: FraudScoreResponse
  property_count: 6
  slug: once-app-fraud-score-response
- name: SubmitReleaseRequest
  property_count: 8
  slug: once-app-submit-release-request
jsonld:
- class_count: 14
  name: Once App Context
  property_count: 73
  slug: once-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at beta.once.app requiring OAuth.
  name: ONCE MCP Server
  slug: once-app-mcp-yml
modified: '2026-11-19'
name: ONCE
nav: Providers
network: true
overview: 'ONCE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accounts API, Agent Auth API, Audio API, and 17 more. Tagged areas include Music, Distribution, Platform, Artists, and Artificial Intelligence.


  The ONCE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ONCE''s developer surface includes authentication, support, signup flow, pricing, engineering blog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: ONCE Plans Pricing
  plan_count: 7
  slug: once-app-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ONCE API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: once-app-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.15
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 55.8
    discoverability: 86.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: ONCE Authentication
  slug: once-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ONCE Domain Security
  slug: once-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: once-app
tags:
- Music
- Distribution
- Platform
- Artists
- Artificial Intelligence
website: https://once.app/
---
