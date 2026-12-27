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
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bunny provides AI‑native billing, CPQ and RevOps APIs as documented in the developer guide.
  name: Bunny API
  slug: bunny-api
- baseURL: https://SUBDOMAIN.bunny.com
  baseurl_source: declared
  description: 'Bunny API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: Bunny API
  slug: bunny-com-api
artifact_total: 13
asyncapis:
- description: ''
  name: Bunny Com Webhooks
  slug: bunny-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/bunny-com/rules/bunny-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bunny-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bunny-com/json-ld/bunny-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bunny-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bunny-com/vocabulary/bunny-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunny-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bunny-com/asyncapi/bunny-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bunny-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bunny-com/data-model/bunny-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bunny-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bunny-com/changelog/bunny-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bunny-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bunny.com/security/
- group: auth
  href: https://artifacts.apis.io/bunny-com/authentication/bunny-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bunny-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bunny-com/conformance/bunny-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunny-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bunny-com/llms/bunny-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunny-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bunny-com/mcp/bunny-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bunny-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/bunny-com/hosts/bunny-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunny-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunny-com/vendors/bunny-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunny-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bunny.com/terms
- group: operate
  title: ''
  type: Support
  url: https://bunny.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://bunny.com/signup/
- group: auth
  title: ''
  type: Security
  url: https://bunny.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bunny.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.bunny.com/guide/tour/product-catalog/plans
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bunny.com/guide/release-notes/jul-3-2025
- group: company
  title: ''
  type: Blog
  url: https://bunny.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bunny.com/guide/getting-started/superdesk-sample-saas-co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bunny.com/
- group: auth
  href: https://artifacts.apis.io/bunny-com/security/bunny-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bunny-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bunny-com/security/bunny-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bunny-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bunny-com/security/bunny-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunny-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bunny.com/
- group: other
  href: https://artifacts.apis.io/bunny-com/privacy/bunny-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bunny-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bunny-com/compliance/bunny-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bunny-com-compliance.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation provides a JSON operations list but no OpenAPI, GraphQL SDL, AsyncAPI, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.bunny.com/developer/api-reference/api-reference.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Bunny is an AI‑native SaaS billing, CPQ and RevOps platform helping B2B SaaS companies manage revenue operations. Headquartered in Santa Monica, California, Bunny offers modern subscription billing, pricing automation, and revenue intelligence tools to streamline complex enterprise deals and accelerate growth. The platform emphasizes agility, accuracy, and reduced operational complexity for fast‑scaling businesses.
image: https://bunny.com/assets/images/og/og-home.png
json_schemas:
- name: GetResponse
  property_count: 4
  slug: bunny-com-get-response
- name: PostGraphqlRequest
  property_count: 2
  slug: bunny-com-post-graphql-request
- name: PostRequest
  property_count: 2
  slug: bunny-com-post-request
jsonld:
- class_count: 3
  name: Bunny Com Context
  property_count: 6
  slug: bunny-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.bunny.com.
  name: Bunny MCP Server
  slug: bunny-com-mcp-yml
modified: '2026-11-03'
name: Bunny
nav: Providers
network: true
overview: 'Bunny is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Billing, CPQ, Revenue Recognition, SaaS Analytics, and Revenue Operations.


  The Bunny catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bunny''s developer surface includes changelog, authentication, support, signup flow, pricing, engineering blog, getting-started guide, and 22 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Bunny API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: bunny-com-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.39
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 39.5
    discoverability: 66.7
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bunny Authentication
  slug: bunny-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bunny Domain Security
  slug: bunny-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bunny Vulnerability Disclosure
  slug: bunny-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Bunny Trust Center
  slug: bunny-com-trust-center
  summary_line: SOC 2
slug: bunny-com
tags:
- Billing
- CPQ
- Revenue Recognition
- SaaS Analytics
- Revenue Operations
- Stripe Integration
- AI Agents
website: https://bunny.com/
---
