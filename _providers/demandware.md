---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 122
  human_in_the_loop: 5
  name: Demandware Agentic Access
  operation_count: 186
  slug: demandware-agentic-access
  summary_line: 186 operations · 122 acting · 5 human-in-the-loop
api_count: 18
apis:
- description: The legacy Open Commerce API (OCAPI, deprecated in favor of SCAPI) — the Shop API for shopper interactions, the Data API for CRUD against instance data, and the Meta API for retrieving formal API desc
  name: Open Commerce API (OCAPI)
  slug: open-commerce-api-ocapi
- baseURL: https://api.commercecloud.salesforce.com
  baseurl_source: declared
  description: The Organizations API from Demandware — 122 operation(s) for organizations.
  name: Demandware Organizations API
  slug: demandware-organizations-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/demandware/capabilities/demandware-capability-edges.yml
  title: Demandware Business Capability Map
  type: CapabilityMap
  url: capabilities/demandware-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/slack/pricing/
- group: agent
  href: https://artifacts.apis.io/demandware/agentic-access/demandware-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/demandware-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/demandware/rules/demandware-rules.yml
  title: ''
  type: Spectral
  url: rules/demandware-rules.yml
- group: design
  href: https://artifacts.apis.io/demandware/json-ld/demandware-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/demandware-context.jsonld
- group: design
  href: https://artifacts.apis.io/demandware/vocabulary/demandware-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/demandware-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/demandware/data-model/demandware-data-model.yml
  title: ''
  type: DataModel
  url: data-model/demandware-data-model.yml
- group: design
  href: https://artifacts.apis.io/demandware/errors/demandware-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/demandware-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/demandware/well-known/demandware-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/demandware-well-known.yml
- group: other
  href: https://artifacts.apis.io/demandware/hosts/demandware-hosts.yml
  title: ''
  type: Hosts
  url: hosts/demandware-hosts.yml
- group: other
  href: https://artifacts.apis.io/demandware/vendors/demandware-vendors.yml
  title: ''
  type: Vendors
  url: vendors/demandware-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/demandware/security/demandware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/demandware-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.salesforce.com/
- group: auth
  href: https://artifacts.apis.io/demandware/security/demandware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demandware-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/products/commerce/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/docs/commerce
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/commerce/commerce-api/guide
- group: docs
  title: ''
  type: APIReference
  url: https://developer.salesforce.com/docs/commerce/commerce-api/references
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/commerce/commerce-api/guide/get-started.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SalesforceCommerceCloud
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/
- group: start
  title: ''
  type: SignUp
  url: https://developer.salesforce.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/salesforce-developers/salesforce-developers/documentation/1qkzgik/salesforce-commerce-b2c
- group: build
  href: https://artifacts.apis.io/demandware/packages/demandware-packages.yml
  title: ''
  type: Packages
  url: packages/demandware-packages.yml
- group: build
  href: https://artifacts.apis.io/demandware/packages/demandware-packages.yml
  title: ''
  type: SDKs
  url: packages/demandware-packages.yml
- group: build
  href: https://artifacts.apis.io/demandware/cli/demandware-cli.yml
  title: ''
  type: CLI
  url: cli/demandware-cli.yml
- group: agent
  href: https://artifacts.apis.io/demandware/mcp/demandware-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/demandware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/demandware/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/demandware/authentication/demandware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/demandware-authentication.yml
- group: auth
  href: https://artifacts.apis.io/demandware/scopes/demandware-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/demandware-scopes.yml
- group: design
  href: https://artifacts.apis.io/demandware/conventions/demandware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/demandware-conventions.yml
- group: design
  href: https://artifacts.apis.io/demandware/conformance/demandware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/demandware-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.salesforce.com/en/compliance/
- group: design
  href: https://artifacts.apis.io/demandware/lifecycle/demandware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/demandware-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.salesforce.com/docs/commerce/b2c-commerce/references/b2c-commerce-ocapi
- group: operate
  href: https://artifacts.apis.io/demandware/changelog/demandware-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/demandware-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: agent
  href: https://artifacts.apis.io/demandware/llms/demandware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/demandware-llms.txt
- group: other
  title: CQuotient
  type: Subsidiary
  url: https://apis.io/providers/cquotient/
created: '2026-07-17'
description: 'Demandware is the cloud commerce platform now sold by Salesforce as Salesforce B2C Commerce Cloud. Founded in 2004 and taken public on the NYSE (DWRE) in 2012, Demandware was acquired by Salesforce in 2016 for roughly $2.8B and rebranded as Salesforce Commerce Cloud. Its developer surface centers on two REST API families: the modern B2C Commerce API (SCAPI) — Shopper APIs, Admin APIs, and the Shopper Login and API Access Service (SLAS) — published as OpenAPI, and the older Open Commerce API (OCAPI, now deprecated) with its Shop, Data, and Meta APIs. The platform ships first-party SDKs (commerce-sdk, commerce-sdk-isomorphic, PWA Kit), a B2C CLI (sfcc-ci and the newer @salesforce/b2c-cli), a developer-experience MCP server, packaged Agent Skills, and Account Manager / SLAS OAuth2 authentication.'
image: https://developer.salesforce.com/resources2/logos/salesforce-developers-logo.png
json_schemas:
- name: LoginRequest
  property_count: 8
  slug: demandware-login-request
- name: PasswordlessLoginRequest
  property_count: 11
  slug: demandware-passwordless-login-request
- name: SessionBridgeTokenRequest
  property_count: 11
  slug: demandware-session-bridge-token-request
- name: TokenRequest
  property_count: 9
  slug: demandware-token-request
- name: TokenResponse
  property_count: 12
  slug: demandware-token-response
- name: TrustedAgentTokenRequest
  property_count: 10
  slug: demandware-trusted-agent-token-request
jsonld:
- class_count: 120
  name: Demandware Context
  property_count: 395
  slug: demandware-context
layout: provider
mcp_servers:
- description: Salesforce publishes a first-party developer-experience MCP server for B2C Commerce (Demandware) as part of the B2C Developer Tooling monorepo. Distributed on npm as @salesforce/b2c-dx-mcp and intende
  name: Demandware MCP Server
  slug: b2c-dx-mcp
modified: '2026-08-21'
name: Demandware
nav: Providers
network: true
overview: 'Demandware publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Organizations API, and 1 more. Tagged areas include Company, Commerce, E-Commerce, Retail, and Commerce Cloud.


  The Demandware catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Demandware''s developer surface includes pricing, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 39 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Demandware API Rules
  rule_count: 61
  severity_counts:
    error: 37
    hint: 0
    info: 8
    warn: 16
  slug: demandware-rules
scopes:
- name: Demandware Scopes
  scope_count: 39
  slug: demandware-scopes
  summary_line: 39 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.96
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 81.4
    discoverability: 80.0
    operational_transparency: 42.9
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/demandware/demandware-2026-07-25T211712.png
security:
- kind: authentication
  name: Demandware Authentication
  slug: demandware-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Demandware Domain Security
  slug: demandware-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Demandware Vulnerability Disclosure
  slug: demandware-vulnerability-disclosure
  summary_line: no policy recorded
slug: demandware
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Commerce Cloud
- Storefront
- Shopper
- Catalog
- Order
- Software-as-a-Service
- Salesforce
website: https://www.salesforce.com/products/commerce/
---
