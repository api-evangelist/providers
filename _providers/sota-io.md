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
  band: agent-aware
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Sota.io REST API provides programmatic access to all platform operations.
  name: Sota.io REST API
  slug: sotaio-rest-api
- baseURL: https://api.sota.io
  baseurl_source: declared
  description: 'sota.io API as documented publicly: 33 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: sota.io API
  slug: sota-io-api
artifact_total: 14
asyncapis:
- description: ''
  name: Sota Io Webhooks
  slug: sota-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/sota-io/rules/sota-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sota-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sota-io/json-ld/sota-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sota-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/sota-io/vocabulary/sota-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sota-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sota-io/asyncapi/sota-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sota-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sota-io/data-model/sota-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sota-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sota-io/authentication/sota-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sota-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/sota-io/conformance/sota-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sota-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sota-io/llms/sota-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sota-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/sota-io/well-known/sota-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sota-io-security.txt
- group: agent
  href: https://artifacts.apis.io/sota-io/well-known/sota-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sota-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sota-io/hosts/sota-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sota-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/sota-io/packages/sota-io-packages.yml
  title: ''
  type: Packages
  url: packages/sota-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sota.io/terms
- group: auth
  title: ''
  type: Security
  url: https://sota.io/security
- group: build
  title: ''
  type: SDKs
  url: https://github.com/sota-deploy/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sota.io/privacy
- group: start
  title: ''
  type: Login
  url: https://sota.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sota-deploy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/sota-deploy/cli/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://sota.io/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/sota-io/security/sota-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sota-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sota-io/security/sota-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sota-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sota.io/
- group: docs
  title: ''
  type: Documentation
  url: https://sota.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://sota.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://sota.io/blog
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://sota.io/docs/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: sota.io is a European‑native Platform‑as‑a‑Service (PaaS) that lets developers deploy Node.js, Next.js, Python and AI‑agent applications directly to EU‑based infrastructure. It offers a CLI, REST API and Model Context Protocol (MCP) integration for AI agents, with automatic HTTPS, managed PostgreSQL, container isolation via gVisor, and full compliance with GDPR, NIS2 and the upcoming EU AI Act. The service is hosted in Germany, avoids US CLOUD‑Act exposure, and provides flat‑rate pricing, enterprise plans and extensive documentation for quick start, custom domains, webhooks and database management.
image: https://sota.io/opengraph-image?793e1bddbac867a1
json_schemas:
- name: GetV1PartnerUsersResponse
  property_count: 9
  slug: sota-io-get-v1-partner-users-response
- name: GetV1ProjectsIdDomainsDomainidResponse
  property_count: 13
  slug: sota-io-get-v1-projects-id-domains-domainid-response
- name: GetV1ProjectsIdDomainsResponse
  property_count: 10
  slug: sota-io-get-v1-projects-id-domains-response
- name: PostV1PartnerUsersResponse
  property_count: 6
  slug: sota-io-post-v1-partner-users-response
- name: PostV1ProjectsIdDomainsResponse
  property_count: 13
  slug: sota-io-post-v1-projects-id-domains-response
- name: PostV1ProjectsIdWebhooksResponse
  property_count: 6
  slug: sota-io-post-v1-projects-id-webhooks-response
jsonld:
- class_count: 33
  name: Sota Io Context
  property_count: 54
  slug: sota-io-context
layout: provider
modified: '2026-11-25'
name: sota.io
nav: Providers
network: true
overview: 'sota.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, EU, Cloud, and Deployment.


  The sota.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  sota.io''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 20 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: sota.io API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: sota-io-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 39.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.97
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    conformance: derived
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: sota.io Authentication
  slug: sota-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: sota.io Domain Security
  slug: sota-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: sota.io Vulnerability Disclosure
  slug: sota-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sota-io
tags:
- Company
- Platform-as-a-Service
- EU
- Cloud
- Deployment
website: https://sota.io/
---
