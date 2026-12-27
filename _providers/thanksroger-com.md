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
    agent_skills: documented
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.thanksroger.com
  baseurl_source: declared
  description: Programmatically create ROGER contracts from workspace templates, supply typed template variable values, optionally have ROGER email the signing link to signers, and receive contract.signed webhook ev
  name: ROGER Developer API
  slug: roger-developer-api
artifact_total: 12
asyncapis:
- description: ''
  name: Thanksroger Com Webhooks
  slug: thanksroger-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/thanksroger-com/plans/thanksroger-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thanksroger-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/rules/thanksroger-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thanksroger-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/json-ld/thanksroger-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thanksroger-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thanksroger-com/vocabulary/thanksroger-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thanksroger-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thanksroger-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/asyncapi/thanksroger-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/thanksroger-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/data-model/thanksroger-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thanksroger-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/thanksroger-com/changelog/thanksroger-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thanksroger-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/conventions/thanksroger-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thanksroger-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thanksroger-com/authentication/thanksroger-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thanksroger-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/lifecycle/thanksroger-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thanksroger-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/thanksroger-com/conformance/thanksroger-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thanksroger-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thanksroger-com/llms/thanksroger-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thanksroger-com-llms.txt
- group: build
  href: https://artifacts.apis.io/thanksroger-com/mcp/thanksroger-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/thanksroger-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thanksroger-com/mcp/thanksroger-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thanksroger-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/thanksroger-com/hosts/thanksroger-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thanksroger-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/thanksroger-com/integrations/thanksroger-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/thanksroger-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/thanksroger-com/vendors/thanksroger-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thanksroger-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thanksroger-com/security/thanksroger-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thanksroger-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thanksroger.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roger.mintlify.app/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roger.mintlify.app/
- group: company
  title: ''
  type: Blog
  url: https://www.thanksroger.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thanksroger.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thanksroger.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thanksroger.com/terms-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.thanksroger.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.thanksroger.com
- group: build
  title: ''
  type: Integrations
  url: https://www.thanksroger.com/integrations
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.thanksroger.com/product-updates
- group: operate
  title: ''
  type: FAQ
  url: https://www.thanksroger.com/faq
created: '2026-12-24'
description: ROGER (thanksroger.com) is a New York e-signature and contract management service backed by Y Combinator, built for startups and small businesses and priced per signed contract rather than per seat. Its Developer API lets a workspace create a contract from a template, fill typed template variables, optionally have ROGER email the signing link, and receive HMAC-signed contract.signed webhooks used to connect HubSpot, Salesforce, Zapier and Google Drive.
image: https://www.thanksroger.com/favicon.svg?v=2
json_schemas:
- name: PostApiV3WorkspacesWorkspaceidContractsRequest
  property_count: 5
  slug: thanksroger-com-post-api-v3-workspaces-workspaceid-contracts-request
- name: PostApiV3WorkspacesWorkspaceidContractsResponse
  property_count: 3
  slug: thanksroger-com-post-api-v3-workspaces-workspaceid-contracts-response
jsonld:
- class_count: 2
  name: Thanksroger Com Context
  property_count: 8
  slug: thanksroger-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at roger.mintlify.app over HTTP; 3 tools listed.
  name: ROGER Developer Documentation
  slug: roger-developer-documentation
modified: '2026-12-24'
name: ROGER
nav: Providers
network: true
overview: 'ROGER is listed with 1 API on the [APIs.io](https://apis.io/) network: Developer API. Tagged areas include Company, E-Signature, Contracts, Contract Management, and Documents.


  The ROGER catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ROGER''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, signup flow, FAQ, and 24 more developer resources.'
plans:
- name: ROGER Plans Pricing
  plan_count: 4
  slug: thanksroger-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: ROGER Rate Limits
  slug: thanksroger-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ROGER API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: thanksroger-com-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 41.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 21.4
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ROGER Authentication
  slug: thanksroger-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ROGER Domain Security
  slug: thanksroger-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: create-and-send-contract
  slug: thanksroger-com-create-and-send-contract
  url: https://artifacts.apis.io/thanksroger-com/skills/thanksroger-com-create-and-send-contract.md
slug: thanksroger-com
tags:
- Company
- E-Signature
- Contracts
- Contract Management
- Documents
- Webhook
- Startups
website: https://www.thanksroger.com/
---
