---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for ordering personalized booklets via agents. Supports payment via bearer token or Stripe shared payment token.
  name: Token of Esteem API
  slug: token-of-esteem-api
- baseURL: https://api.tokenofesteem.com
  baseurl_source: declared
  description: Token of Esteem API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Token of Esteem API
  slug: tokenofesteem-com-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/tokenofesteem-com/rules/tokenofesteem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tokenofesteem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tokenofesteem-com/vocabulary/tokenofesteem-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokenofesteem-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tokenofesteem-com/conformance/tokenofesteem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokenofesteem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokenofesteem-com/llms/tokenofesteem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokenofesteem-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokenofesteem-com/mcp/tokenofesteem-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tokenofesteem-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/tokenofesteem-com/hosts/tokenofesteem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokenofesteem-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokenofesteem
- group: auth
  href: https://artifacts.apis.io/tokenofesteem-com/security/tokenofesteem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokenofesteem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokenofesteem.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokenofesteem.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokenofesteem.com/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation page exists but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://api.tokenofesteem.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Token of Esteem is a small press that creates personalized 16‑page manuals on commission, written by language models and illustrated with original line art. Customers provide a structured brief about a recipient, choose one of three comedic voices, and receive a handcrafted booklet mailed to the recipient. The service blends AI‑generated content with physical printing, offering unique, custom‑made keepsakes for personal celebrations.
image: https://tokenofesteem.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tokenofesteem.com.
  name: Token of Esteem MCP Server
  slug: tokenofesteem-com-mcp-yml
modified: '2026-11-26'
name: Token of Esteem
nav: Providers
network: true
overview: 'Token of Esteem is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Publishing, Personalized, AI-generated, and Handmade.


  The Token of Esteem catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Token of Esteem API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: tokenofesteem-com-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Token of Esteem Domain Security
  slug: tokenofesteem-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tokenofesteem-com
tags:
- Company
- Publishing
- Personalized
- AI-generated
- Handmade
website: https://tokenofesteem.com/
---
