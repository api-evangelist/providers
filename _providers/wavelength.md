---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.wavelength.cx
  baseurl_source: declared
  description: REST API for sending data from your own integrations into Wavelength (formerly Assembly) and maintaining it - accounts (companies and customers), account labels, notes, additional properties, contacts
  name: Wavelength External API
  slug: wavelength-external-api
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 browser sign-in) that connects Wavelength to Claude, Cursor, ChatGPT or any MCP client to ask questions about accounts, meetings, contacts and deals in pl
  name: Wavelength MCP Server
  slug: wavelength-mcp-server
artifact_total: 19
common:
- group: operate
  href: https://artifacts.apis.io/wavelength/rate-limits/wavelength-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wavelength-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wavelength/rules/wavelength-rules.yml
  title: ''
  type: Spectral
  url: rules/wavelength-rules.yml
- group: design
  href: https://artifacts.apis.io/wavelength/json-ld/wavelength-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wavelength-context.jsonld
- group: design
  href: https://artifacts.apis.io/wavelength/vocabulary/wavelength-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wavelength-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wavelength/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wavelength/data-model/wavelength-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wavelength-data-model.yml
- group: design
  href: https://artifacts.apis.io/wavelength/conventions/wavelength-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wavelength-conventions.yml
- group: design
  href: https://artifacts.apis.io/wavelength/conventions/wavelength-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wavelength-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wavelength/authentication/wavelength-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wavelength-authentication.yml
- group: design
  href: https://artifacts.apis.io/wavelength/errors/wavelength-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wavelength-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wavelength/conformance/wavelength-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wavelength-conformance.yml
- group: other
  href: https://artifacts.apis.io/wavelength/overlays/wavelength-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wavelength-openapi-generated-overlay.yaml
- group: other
  href: https://artifacts.apis.io/wavelength/a2a/wavelength-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wavelength-a2a.yml
- group: build
  href: https://artifacts.apis.io/wavelength/mcp/wavelength-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/wavelength-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/wavelength/mcp/wavelength-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wavelength-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wavelength/well-known/wavelength-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wavelength-well-known.yml
- group: other
  href: https://artifacts.apis.io/wavelength/hosts/wavelength-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wavelength-hosts.yml
- group: build
  href: https://artifacts.apis.io/wavelength/integrations/wavelength-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wavelength-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wavelength/vendors/wavelength-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wavelength-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.wavelength.cx/
- group: auth
  href: https://artifacts.apis.io/wavelength/security/wavelength-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavelength-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.wavelength.cx/about
- group: company
  title: ''
  type: Blog
  url: https://www.wavelength.cx/blogs
- group: build
  title: ''
  type: Integrations
  url: https://www.wavelength.cx/integrations
- group: operate
  title: ''
  type: Support
  url: https://www.wavelength.cx/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wavelength.cx/legals/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wavelength.cx/legals/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wavelengthcx
created: '2026-12-24'
description: Wavelength (formerly Assembly, rebranded February 2025) is an AI-native customer intelligence platform and CRM purpose-built for post-sales and go-to-market teams. It unifies conversational, usage and revenue data from across a company's data stack into a single system, uses AI agents to surface customer signals and prioritize accounts, lets teams query revenue data in natural language, and offers an agent builder for personalized outreach at scale. Backed by Y Combinator.
image: https://framerusercontent.com/images/9RB3aTvGgokip3AxDFx82RqPxMM.png
json_schemas:
- name: GetAccountsAccountComResponse
  property_count: 3
  slug: wavelength-get-accounts-account-com-response
- name: GetAccounts0194516252Fc739B98DeE2Ac9F2Eec49Response
  property_count: 3
  slug: wavelength-get-accounts0194516252-fc739-b98-de-e2-ac9-f2-eec49-response
- name: GetInteractionsResponse
  property_count: 3
  slug: wavelength-get-interactions-response
- name: GetInteractions01Kxnwca9Y6E2Qrb9FshdqzkgsResponse
  property_count: 2
  slug: wavelength-get-interactions01-kxnwca9-y6-e2-qrb9-fshdqzkgs-response
- name: PostAccountsCreateNoteRequest
  property_count: 6
  slug: wavelength-post-accounts-create-note-request
- name: PutDeals0194516252Fc739B98DeE2Ac9F2Eec49Request
  property_count: 5
  slug: wavelength-put-deals0194516252-fc739-b98-de-e2-ac9-f2-eec49-request
jsonld:
- class_count: 83
  name: Wavelength Context
  property_count: 36
  slug: wavelength-context
layout: provider
mcp_servers:
- description: Wavelength's official remote MCP server. It connects Claude, Cursor, ChatGPT or any MCP client to one Wavelength organization so a user can read and write accounts, meetings, contacts, deals, interact
  name: Wavelength MCP Server
  slug: wavelength-mcp-server
modified: '2026-12-24'
name: Wavelength
nav: Providers
network: true
overview: 'Wavelength is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including External API, and 1 more. Tagged areas include Company, CRM, Customer Success, Artificial Intelligence, and Revenue Intelligence.


  The Wavelength catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wavelength''s developer surface includes authentication, engineering blog, support, and 25 more developer resources.'
plans:
- name: Wavelength Plans Pricing
  plan_count: 0
  slug: wavelength-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Wavelength Rate Limits
  slug: wavelength-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Wavelength API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 8
  slug: wavelength-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.78
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wavelength Authentication
  slug: wavelength-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wavelength Domain Security
  slug: wavelength-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: manage-deals-and-contacts
  slug: wavelength-manage-deals-and-contacts
  url: https://artifacts.apis.io/wavelength/skills/wavelength-manage-deals-and-contacts.md
- name: reply-to-an-interaction
  slug: wavelength-reply-to-an-interaction
  url: https://artifacts.apis.io/wavelength/skills/wavelength-reply-to-an-interaction.md
- name: sync-accounts-from-your-system
  slug: wavelength-sync-accounts-from-your-system
  url: https://artifacts.apis.io/wavelength/skills/wavelength-sync-accounts-from-your-system.md
- name: track-product-usage
  slug: wavelength-track-product-usage
  url: https://artifacts.apis.io/wavelength/skills/wavelength-track-product-usage.md
slug: wavelength
tags:
- Company
- CRM
- Customer Success
- Artificial Intelligence
- Revenue Intelligence
- Post-Sales
- AI Agents
- Customer Data
website: https://www.wavelength.cx/
---
