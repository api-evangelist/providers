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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: SelfBadge Agentic Access
  operation_count: 15
  slug: selfbadge-com-agentic-access
  summary_line: 15 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://selfbadge.com
  baseurl_source: declared
  description: Organizations and the people linked to them.
  name: SelfBadge Organizations API
  slug: selfbadge-com-organizations-api
- baseURL: https://selfbadge.com
  baseurl_source: declared
  description: 'For partners with an OAuth client: draft profiles, signed claim links, attested claims, plans and revocations.'
  name: SelfBadge Partners API
  slug: selfbadge-com-partners-api
- baseURL: https://selfbadge.com
  baseurl_source: declared
  description: Find and read people's profiles.
  name: SelfBadge People API
  slug: selfbadge-com-people-api
artifact_total: 19
asyncapis:
- description: ''
  name: Selfbadge Com Webhooks
  slug: selfbadge-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/selfbadge-com/agentic-access/selfbadge-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/selfbadge-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/selfbadge-com/plans/selfbadge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/selfbadge-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/rules/selfbadge-com-rules.yml
  title: ''
  type: Spectral
  url: rules/selfbadge-com-rules.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/json-ld/selfbadge-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/selfbadge-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/selfbadge-com/vocabulary/selfbadge-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selfbadge-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/asyncapi/selfbadge-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/selfbadge-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/data-model/selfbadge-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/selfbadge-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/conventions/selfbadge-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/selfbadge-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/conventions/selfbadge-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/selfbadge-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/security/selfbadge-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/selfbadge-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/errors/selfbadge-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/selfbadge-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/selfbadge-com/conformance/selfbadge-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selfbadge-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selfbadge-com/llms/selfbadge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selfbadge-com-llms.txt
- group: build
  href: https://artifacts.apis.io/selfbadge-com/mcp/selfbadge-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/selfbadge-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/selfbadge-com/mcp/selfbadge-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/selfbadge-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/well-known/selfbadge-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/selfbadge-com-security.txt
- group: agent
  href: https://artifacts.apis.io/selfbadge-com/well-known/selfbadge-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/selfbadge-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/selfbadge-com/hosts/selfbadge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/selfbadge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/selfbadge-com/vendors/selfbadge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/selfbadge-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://selfbadge.com/press
- group: start
  title: ''
  type: Login
  url: https://selfbadge.com/signin
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/scopes/selfbadge-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/selfbadge-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/authentication/selfbadge-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/selfbadge-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/security/selfbadge-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/selfbadge-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/selfbadge-com/security/selfbadge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selfbadge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://selfbadge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://selfbadge.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://selfbadge.com/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://selfbadge.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://selfbadge.com/terms
- group: operate
  title: ''
  type: Support
  url: https://selfbadge.com/contact
created: '2026-11-24'
description: SelfBadge provides AI‑enhanced personal profile pages that aggregate verified professional information about individuals. Users can create a public SelfBadge at selfbadge.com/<handle> which includes name, roles, employers, education, credentials, awards, languages, and links to their own accounts and websites. The platform offers a public lookup API and an MCP server for AI agents, delivering JSON‑LD and structured data with verification levels, helping AI assistants and search engines distinguish between namesakes and present accurate, up‑to‑date profiles.
image: https://selfbadge.com/og/home.png
json_schemas:
- name: AttestedClaimRequest
  property_count: 6
  slug: selfbadge-com-attested-claim-request
- name: DraftRequest
  property_count: 11
  slug: selfbadge-com-draft-request
- name: ProfilePatch
  property_count: 4
  slug: selfbadge-com-profile-patch
- name: ProfileStatus
  property_count: 18
  slug: selfbadge-com-profile-status
- name: PublicProfile
  property_count: 17
  slug: selfbadge-com-public-profile
- name: RevocationResult
  property_count: 7
  slug: selfbadge-com-revocation-result
jsonld:
- class_count: 37
  name: Selfbadge Com Context
  property_count: 90
  slug: selfbadge-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at selfbadge.com.
  name: SelfBadge MCP Server
  slug: selfbadge-com-mcp-yml
modified: '2026-11-24'
name: SelfBadge
nav: Providers
network: true
overview: 'SelfBadge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Organizations API, Partners API, and People API. Tagged areas include Verified Profiles, AI Check, Structured Data, Person Schema, and Organization Profiles.


  The SelfBadge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SelfBadge''s developer surface includes authentication, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: SelfBadge Plans Pricing
  plan_count: 3
  slug: selfbadge-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: SelfBadge API Rules
  rule_count: 72
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 9
  slug: selfbadge-com-rules
scopes:
- name: SelfBadge Scopes
  scope_count: 7
  slug: selfbadge-com-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.74
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 79.5
    developer_ergonomics: 32.6
    discoverability: 86.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SelfBadge Authentication
  slug: selfbadge-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: SelfBadge Domain Security
  slug: selfbadge-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SelfBadge Vulnerability Disclosure
  slug: selfbadge-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: selfbadge-com
tags:
- Verified Profiles
- AI Check
- Structured Data
- Person Schema
- Organization Profiles
website: https://selfbadge.com/
---
