---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Space Context Agentic Access
  operation_count: 29
  slug: spacecontext-app-agentic-access
  summary_line: 29 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Agent API from Space Context — 1 operation(s) for agent.
  name: Space Context Agent API
  slug: spacecontext-app-agent-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Auth API from Space Context — 2 operation(s) for auth.
  name: Space Context Auth API
  slug: spacecontext-app-auth-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Capture Profiles API from Space Context — 2 operation(s) for capture profiles.
  name: Space Context Capture Profiles API
  slug: spacecontext-app-capture-profiles-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Frames API from Space Context — 1 operation(s) for frames.
  name: Space Context Frames API
  slug: spacecontext-app-frames-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Me API from Space Context — 1 operation(s) for me.
  name: Space Context Me API
  slug: spacecontext-app-me-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Media API from Space Context — 1 operation(s) for media.
  name: Space Context Media API
  slug: spacecontext-app-media-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Openapi.json API from Space Context — 1 operation(s) for openapi.json.
  name: Space Context Openapi.json API
  slug: spacecontext-app-openapi-json-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Scans API from Space Context — 5 operation(s) for scans.
  name: Space Context Scans API
  slug: spacecontext-app-scans-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Search API from Space Context — 1 operation(s) for search.
  name: Space Context Search API
  slug: spacecontext-app-search-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Space Context API API from Space Context — 1 operation(s) for space context api.
  name: Space Context Space Context API
  slug: spacecontext-app-space-context-api-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Spaces API from Space Context — 8 operation(s) for spaces.
  name: Space Context Spaces API
  slug: spacecontext-app-spaces-api
- baseURL: https://api.spacecontext.app/v1
  baseurl_source: declared
  description: The Wallet API from Space Context — 1 operation(s) for wallet.
  name: Space Context Wallet API
  slug: spacecontext-app-wallet-api
artifact_total: 25
asyncapis:
- description: ''
  name: Spacecontext App Webhooks
  slug: spacecontext-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/spacecontext-app/capabilities/spacecontext-app-capability-edges.yml
  title: Space Context Business Capability Map
  type: CapabilityMap
  url: capabilities/spacecontext-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spacecontext-app/agentic-access/spacecontext-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacecontext-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/spacecontext-app/plans/spacecontext-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spacecontext-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/rules/spacecontext-app-rules.yml
  title: ''
  type: Spectral
  url: rules/spacecontext-app-rules.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/json-ld/spacecontext-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spacecontext-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/spacecontext-app/vocabulary/spacecontext-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spacecontext-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/asyncapi/spacecontext-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spacecontext-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/data-model/spacecontext-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spacecontext-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/spacecontext-app/cli/spacecontext-app-cli.yml
  title: ''
  type: CLI
  url: cli/spacecontext-app-cli.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/conventions/spacecontext-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spacecontext-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/conventions/spacecontext-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spacecontext-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spacecontext-app/authentication/spacecontext-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacecontext-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/errors/spacecontext-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spacecontext-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spacecontext-app/conformance/spacecontext-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spacecontext-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spacecontext-app/llms/spacecontext-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spacecontext-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/spacecontext-app/well-known/spacecontext-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spacecontext-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/spacecontext-app/hosts/spacecontext-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spacecontext-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/spacecontext-app/vendors/spacecontext-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spacecontext-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/spacecontext-app/packages/spacecontext-app-packages.yml
  title: ''
  type: SDKs
  url: packages/spacecontext-app-packages.yml
- group: build
  href: https://artifacts.apis.io/spacecontext-app/packages/spacecontext-app-packages.yml
  title: ''
  type: Packages
  url: packages/spacecontext-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/spacecontext-app/security/spacecontext-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacecontext-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spacecontext.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.spacecontext.app/
- group: docs
  title: ''
  type: Documentation
  url: https://spacecontext.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://spacecontext.app/docs/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://spacecontext.app/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://spacecontext.app/support/
- group: company
  title: ''
  type: Blog
  url: https://spacecontext.app/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/finikoslab
- group: commercial
  title: ''
  type: Pricing
  url: https://spacecontext.app/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spacecontext.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spacecontext.app/terms/
created: '2026-11-25'
description: Space Context provides a mobile app that converts a two‑minute narrated video walkthrough of any physical space into a visual PDF, an AI Agent Skill, and structured JSON. The service automatically maps rooms, furniture, appliances and condition, creating a permanent, encrypted record for use by property managers, homeowners, offices, real‑estate agencies, insurance claims and AI developers.
image: https://spacecontext.app/icon/og-space-context.png
json_schemas:
- name: FrameCheck
  property_count: 8
  slug: spacecontext-app-frame-check
- name: ScanCreateRequest
  property_count: 1
  slug: spacecontext-app-scan-create-request
- name: Scan
  property_count: 13
  slug: spacecontext-app-scan
- name: SpaceDiff
  property_count: 10
  slug: spacecontext-app-space-diff
- name: SpaceDocument
  property_count: 20
  slug: spacecontext-app-space-document
- name: Wallet
  property_count: 9
  slug: spacecontext-app-wallet
jsonld:
- class_count: 57
  name: Spacecontext App Context
  property_count: 166
  slug: spacecontext-app-context
layout: provider
modified: '2026-11-25'
name: Space Context
nav: Providers
network: true
overview: 'Space Context publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent API, Auth API, Capture Profiles API, and 9 more. Tagged areas include Home Inventory, Real Estate, Insurance, AI Agents, and Facilities.


  The Space Context catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Space Context''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Space Context Plans Pricing
  plan_count: 3
  slug: spacecontext-app-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Space Context API Rules
  rule_count: 51
  severity_counts:
    error: 35
    hint: 0
    info: 5
    warn: 11
  slug: spacecontext-app-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 16.6
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 72.1
    discoverability: 83.9
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Space Context Authentication
  slug: spacecontext-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Space Context Domain Security
  slug: spacecontext-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spacecontext-app
tags:
- Home Inventory
- Real Estate
- Insurance
- AI Agents
- Facilities
website: https://spacecontext.app/
---
