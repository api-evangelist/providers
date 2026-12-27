---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pagelive API provides endpoints for managing proposals, reports, and decks via the MCP documented at https://pagelive.io/mcp. The docs are HTML pages without a published OpenAPI spec.
  name: Pagelive API
  slug: pagelive-api
- baseURL: https://app.pagelive.io
  baseurl_source: declared
  description: 'Pagelive API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Pagelive API
  slug: pagelive-io-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/pagelive-io/plans/pagelive-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagelive-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagelive-io/rules/pagelive-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pagelive-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pagelive-io/json-ld/pagelive-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagelive-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagelive-io/vocabulary/pagelive-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagelive-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pagelive-io/data-model/pagelive-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagelive-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pagelive-io/authentication/pagelive-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagelive-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pagelive-io/conformance/pagelive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagelive-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagelive-io/llms/pagelive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagelive-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/pagelive-io/well-known/pagelive-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagelive-io-security.txt
- group: auth
  href: https://artifacts.apis.io/pagelive-io/well-known/pagelive-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagelive-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/pagelive-io/well-known/pagelive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagelive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagelive-io/hosts/pagelive-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagelive-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagelive-io/vendors/pagelive-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagelive-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pagelive.io/security
- group: start
  title: ''
  type: Login
  url: https://app.pagelive.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://pagelive.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pagelive
- group: auth
  href: https://artifacts.apis.io/pagelive-io/security/pagelive-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagelive-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagelive-io/security/pagelive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagelive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagelive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://pagelive.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pagelive.io/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://pagelive.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://pagelive.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagelive.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagelive.io/privacy
coverage:
  checked: '2026-11-20'
  detail: Provider documentation is HTML pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 0
    url: https://api.pagelive.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Pagelive provides a platform for securely sharing AI‑generated proposals, reports, and decks via private, branded links. Users can publish HTML or PDF content directly from AI tools like Claude, Cursor, or Codex, and control access with passwords or verified email gates. The service includes link‑tracking analytics, client comments, approvals, and alerts, all hosted on the user’s own domain or a Pagelive subdomain. Data is stored in Western Europe, with SOC 2 Type II‑ready infrastructure and default no‑indexing to protect confidentiality. Free tier offers two live pages, with paid plans for unlimited usage.
image: https://pagelive.io/og-image.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 4
  slug: pagelive-io-post-api-mcp-request
jsonld:
- class_count: 1
  name: Pagelive Io Context
  property_count: 4
  slug: pagelive-io-context
layout: provider
modified: '2026-11-20'
name: Pagelive
nav: Providers
network: true
overview: 'Pagelive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Document Sharing, Secure Links, Software-as-a-Service, and Collaboration.


  The Pagelive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pagelive''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, engineering blog, and 20 more developer resources.'
plans:
- name: Pagelive Plans Pricing
  plan_count: 3
  slug: pagelive-io-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Pagelive API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: pagelive-io-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 39.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pagelive Authentication
  slug: pagelive-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pagelive Domain Security
  slug: pagelive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pagelive Vulnerability Disclosure
  slug: pagelive-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pagelive-io
tags:
- Artificial Intelligence
- Document Sharing
- Secure Links
- Software-as-a-Service
- Collaboration
website: https://pagelive.io/
---
