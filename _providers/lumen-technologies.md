---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lumen Technologies Agentic Access
  operation_count: 4
  slug: lumen-technologies-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: The Lumen Network API provides programmatic access to Lumen's network and data services. The Developer Center enables access to simple, global, secure, and reliable network APIs that allow customers t
  name: Lumen Network API
  slug: network-api
- baseURL: https://api.lumen.com
  baseurl_source: declared
  description: Bandwidth provisioning and adjustment
  name: Lumen Technologies Bandwidth API
  slug: lumen-technologies-bandwidth-api
- baseURL: https://api.lumen.com
  baseurl_source: declared
  description: Manage internet connections
  name: Lumen Technologies Connections API
  slug: lumen-technologies-connections-api
artifact_total: 19
collections:
- collection_type: open
  name: Lumen Internet On-Demand API
  slug: open-lumen-internet-on-demand-api
- collection_type: open
  name: Lumen Internet On-Demand Bandwidth API
  slug: open-lumen-technologies-bandwidth-api
- collection_type: open
  name: Lumen Internet On-Demand Bandwidth Connections API
  slug: open-lumen-technologies-connections-api
common:
- group: design
  href: https://artifacts.apis.io/lumen-technologies/rules/lumen-technologies-rules.yml
  title: ''
  type: Spectral
  url: rules/lumen-technologies-rules.yml
- group: design
  href: https://artifacts.apis.io/lumen-technologies/json-ld/lumen-technologies-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumen-technologies-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumen-technologies/vocabulary/lumen-technologies-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumen-technologies-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumen-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumen-technologies/data-model/lumen-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumen-technologies-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumen-technologies/errors/lumen-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumen-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumen-technologies/conformance/lumen-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumen-technologies-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumen-technologies/llms/lumen-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumen-technologies-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumen-technologies/well-known/lumen-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumen-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumen-technologies/hosts/lumen-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumen-technologies-hosts.yml
- group: build
  href: https://artifacts.apis.io/lumen-technologies/integrations/lumen-technologies-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lumen-technologies-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lumen-technologies/vendors/lumen-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumen-technologies-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://connect.lumen.com/services/security/anon?state=eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJyZXNwb25zZV90eXBlIjoidG9rZW4iLCJjbGllbnRfaWQiOiJwby1kZXZjZW50ZXItZnJvbnRlbmQtYXBwIiwicmVkaXJlY3RfdXJpIjoiaHR0cHM6Ly9kZXZlbG9wZXIubHVtZW4uY29tL2RldmNlbnRlci9sb2dpbiIsInN0YXRlIjoiL2hvbWV8fHNwfHxmNzBjNWU4ZS0xZTAzLTQ4OGItYjg4MS01OGVjYzljOWUwOWEifQ.
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumen.com/en-us/about/legal/privacy-center.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lumen.com/en-us/services/pricing.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.lumen.com/blog-and-news/en-us/newsroom
- group: start
  title: ''
  type: Login
  url: https://controlcenter.lumen.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lumen.com/lumen-connect/general/release-notes/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lumen.com/lumen-connect/getting-started/
- group: commercial
  href: https://artifacts.apis.io/lumen-technologies/plans/lumen-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumen-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lumen-technologies/rate-limits/lumen-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumen-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumen-technologies/finops/lumen-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/lumen-technologies-finops.yml
- group: other
  href: https://artifacts.apis.io/lumen-technologies/capabilities/lumen-technologies-capability-edges.yml
  title: Lumen Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/lumen-technologies-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumen-technologies/agentic-access/lumen-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumen-technologies-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lumen-technologies/security/lumen-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumen-technologies-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lumen-technologies/authentication/lumen-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumen-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumen-technologies/scopes/lumen-technologies-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lumen-technologies-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Lumen-Technologies-LLC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lumentechnologies
- group: company
  title: ''
  type: Website
  url: https://www.lumen.com
- group: start
  title: ''
  type: Portal
  url: https://developer.lumen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lumen.com/library
- group: operate
  title: ''
  type: FAQ
  url: https://developer.lumen.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.lumen.com/help/en-us/developer-center.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumen.com/en-us/about/legal/api-developer-terms-and-conditions.html
- group: build
  title: ''
  type: Integrations
  url: https://www.lumen.com/en-us/partner/channel-partner-program.html
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.lumen.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/lumen-technologies/terms/lumen-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lumen-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lumen-technologies/eligibility/lumen-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lumen-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lumen-technologies/data-license/lumen-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lumen-technologies-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation pages are served as HTML/JS shells with no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL files found.
  evidence:
  - status: 404
    url: https://api.lumen.com/openapi.json
  - status: 404
    url: https://api.lumen.com/openapi.yaml
  - status: 404
    url: https://api.lumen.com/swagger.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-21'
description: Lumen Technologies is a multinational technology company that provides networking, edge cloud, security, communication, collaboration, and managed professional services to enterprises and consumers worldwide. Its Developer Center offers REST APIs enabling customers to programmatically provision, configure, and manage network and bandwidth services across a global fiber infrastructure, with OAuth 2.0 client‑credentials authentication and detailed documentation for integration.
finops:
- has_sources: true
  method: generated
  name: Lumen Technologies Finops
  primary_unit: ''
  service_category: Networking
  slug: lumen-technologies-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumen-technologies.png
json_schemas:
- name: BandwidthUpdate
  property_count: 2
  slug: lumen-technologies-bandwidth-update
- name: ConnectionRequest
  property_count: 3
  slug: lumen-technologies-connection-request
- name: Connection
  property_count: 5
  slug: lumen-technologies-connection
jsonld:
- class_count: 3
  name: Lumen Technologies Context
  property_count: 8
  slug: lumen-technologies-context
layout: provider
modified: '2026-05-19'
name: Lumen Technologies
nav: Providers
network: true
overview: 'Lumen Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Bandwidth API, Connections API, and 1 more. Tagged areas include Bandwidth, Edge Cloud, Fiber, Infrastructure, and Internet.


  The Lumen Technologies catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumen Technologies'' developer surface includes pricing, changelog, getting-started guide, authentication, developer portal, documentation, FAQ, and 33 more developer resources.'
plans:
- name: Lumen Technologies Plans Pricing
  plan_count: 2
  slug: lumen-technologies-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: Lumen Technologies Rate Limits
  slug: lumen-technologies-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Lumen Technologies API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: lumen-technologies-rules
scopes:
- name: Lumen Technologies Scopes
  scope_count: 2
  slug: lumen-technologies-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 20.4
      score: 30.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.87
  coverage:
    artifact_dirs: 32
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 43.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumen-technologies/lumen-technologies-2026-06-20T184754.png
security:
- kind: authentication
  name: Lumen Technologies Authentication
  slug: lumen-technologies-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lumen Technologies Domain Security
  slug: lumen-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: internet-on-demand
  slug: lumen-technologies-internet-on-demand
  url: https://artifacts.apis.io/lumen-technologies/skills/lumen-technologies-internet-on-demand.md
slug: lumen-technologies
tags:
- Bandwidth
- Edge Cloud
- Fiber
- Infrastructure
- Internet
- Networks
- Networking
- Security
- Telecommunications
- Internet Service Provider
- Historical
website: https://www.lumen.com
---
