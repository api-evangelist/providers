---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reference Source provides 285 curated datasets via a JSON-RPC API.
  name: Referencesource API
  slug: referencesource-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/referencesource-org/llms/referencesource-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referencesource-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/referencesource-org/mcp/referencesource-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/referencesource-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/referencesource-org/hosts/referencesource-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/referencesource-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/referencesource-org/vendors/referencesource-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/referencesource-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/referencesource-org/security/referencesource-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referencesource-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://referencesource.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://referencesource.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://referencesource.org/terms/
- group: commercial
  href: https://artifacts.apis.io/referencesource-org/terms/referencesource-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/referencesource-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/referencesource-org/privacy/referencesource-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/referencesource-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/referencesource-org/eligibility/referencesource-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/referencesource-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/referencesource-org/ai-preferences/referencesource-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/referencesource-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/referencesource-org/data-license/referencesource-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/referencesource-org-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The provider's website offers a JSON‑RPC API but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://referencesource.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Reference Source provides a curated data catalog of 285 reference datasets and over 109,667 records, assembled from 866 primary sources. Every value includes the source URL and the exact quoted sentence, verified on the shown date.
image: https://referencesource.org/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at referencesource.org.
  name: referencesource-org MCP Server
  slug: referencesource-org-mcp-yml
modified: '2026-10-29'
name: referencesource-org
nav: Providers
network: true
overview: referencesource-org is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Catalog, Reference, and Open Data.
random_paper: 13
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 13.3
      score: 8.5
      weight: 0.15
    base: 13.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/referencesource-org/referencesource-org-2026-11-03T142112.png
security:
- kind: authentication
  name: referencesource-org Authentication
  slug: referencesource-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: referencesource-org Domain Security
  slug: referencesource-org-domain-security
  summary_line: TLSv1.3
slug: referencesource-org
tags:
- Data
- Catalog
- Reference
- Open Data
website: https://referencesource.org/
---
