---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
api_count: 1
apis:
- baseURL: https://crela.io
  baseurl_source: declared
  conformant_ops: 1
  description: 'Crela Agent API: the REST API behind the @crela/mcp server that lets creators and CI/CD list their tools, precheck and submit builds, get presigned upload URLs, upload media and read review status, au'
  name: Crela API
  slug: crela-io-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/crela-io/rate-limits/crela-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crela-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crela-io/plans/crela-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crela-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crela-io/rules/crela-io-rules.yml
  title: ''
  type: Spectral
  url: rules/crela-io-rules.yml
- group: design
  href: https://artifacts.apis.io/crela-io/json-ld/crela-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crela-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/crela-io/vocabulary/crela-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crela-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crela-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crela-io/data-model/crela-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crela-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/crela-io/cli/crela-io-cli.yml
  title: ''
  type: CLI
  url: cli/crela-io-cli.yml
- group: design
  href: https://artifacts.apis.io/crela-io/conventions/crela-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crela-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crela-io/authentication/crela-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crela-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/crela-io/errors/crela-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crela-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crela-io/conformance/crela-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crela-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/crela-io/overlays/crela-io-crela-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crela-io-crela-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crela-io/llms/crela-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crela-io-llms.txt
- group: build
  href: https://artifacts.apis.io/crela-io/mcp/crela-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crela-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crela-io/mcp/crela-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crela-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/crela-io/well-known/crela-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/crela-io-security.txt
- group: agent
  href: https://artifacts.apis.io/crela-io/well-known/crela-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crela-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/crela-io/hosts/crela-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crela-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/crela-io/integrations/crela-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crela-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/crela-io/packages/crela-io-packages.yml
  title: ''
  type: SDKs
  url: packages/crela-io-packages.yml
- group: build
  href: https://artifacts.apis.io/crela-io/packages/crela-io-packages.yml
  title: ''
  type: Packages
  url: packages/crela-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://crela.io/
- group: auth
  href: https://artifacts.apis.io/crela-io/security/crela-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crela-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/crela-io/security/crela-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crela-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://crela.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://crela.io/docs#rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://crela.io/docs#quickstart
- group: company
  title: ''
  type: Blog
  url: https://crela.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://crela.io/auth/register
- group: start
  title: ''
  type: Login
  url: https://crela.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crela.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crela.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://crela.io/security
- group: other
  title: ''
  type: Imprint
  url: https://crela.io/imprint
- group: commercial
  href: https://artifacts.apis.io/crela-io/terms/crela-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crela-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crela-io/privacy/crela-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crela-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crela-io/eligibility/crela-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crela-io-eligibility.yml
created: '2026-11-04'
description: Crela is a marketplace for desktop software from independent creators, operated by Crela UG (haftungsbeschränkt) of Kolbermoor, Germany. Buyers purchase tools, apps and games once and keep them, running everything from a single launcher; every build passes a 12-stage review (malware scanning, dependency vulnerability checks, static binary analysis and an AI review) before listing. Creators can publish from coding agents through the local @crela/mcp MCP server or a REST API for listing, build precheck, submission, presigned upload and review status.
image: https://crela.io/opengraph-image.png
json_schemas:
- name: GetApiAgentRequirementsResponse
  property_count: 3
  slug: crela-io-get-api-agent-requirements-response
- name: PostApiAgentSoftwareResponse
  property_count: 3
  slug: crela-io-post-api-agent-software-response
- name: PostApiAgentSoftwareToolIdBuildResponse
  property_count: 7
  slug: crela-io-post-api-agent-software-tool-id-build-response
jsonld:
- class_count: 3
  name: Crela Io Context
  property_count: 9
  slug: crela-io-context
layout: provider
mcp_servers:
- description: Crela ships two MCP surfaces. A hosted, keyless discovery connector at https://crela.io/mcp (search_software, get_software), confirmed by a live initialize + tools/list on 2026-11-04; and the local st
  name: Crela MCP Servers
  slug: crela-mcp-servers
modified: '2026-11-04'
name: Crela
nav: Providers
network: true
overview: 'Crela is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Marketplace, Desktop Software, Independent Creators, and Software Distribution.


  The Crela catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crela''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, signup flow, and 31 more developer resources.'
plans:
- name: Crela Plans Pricing
  plan_count: 1
  slug: crela-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Crela Rate Limits
  slug: crela-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Crela API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: crela-io-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 45.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.64
  coverage:
    artifact_dirs: 31
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crela Authentication
  slug: crela-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Crela Domain Security
  slug: crela-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Crela Vulnerability Disclosure
  slug: crela-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: crela-publish-new-software
  slug: crela-io-publish-new-software
  url: https://artifacts.apis.io/crela-io/skills/crela-io-publish-new-software.md
- name: crela-ship-new-version
  slug: crela-io-ship-new-version
  url: https://artifacts.apis.io/crela-io/skills/crela-io-ship-new-version.md
slug: crela-io
tags:
- Company
- Software Marketplace
- Desktop Software
- Independent Creators
- Software Distribution
- Security Review
- MCP
- REST API
website: https://crela.io/
---
