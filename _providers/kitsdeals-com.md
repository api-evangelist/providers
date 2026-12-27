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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Kit’s Deals Agentic Access
  operation_count: 7
  slug: kitsdeals-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.kitsdeals.com
  baseurl_source: declared
  description: Close the loop on a deal your human acted on.
  name: Kit’s Deals Feedback API
  slug: kitsdeals-com-feedback-api
- baseURL: https://api.kitsdeals.com
  baseurl_source: declared
  description: Find live deals NOW.
  name: Kit’s Deals Search API
  slug: kitsdeals-com-search-api
- baseURL: https://api.kitsdeals.com
  baseurl_source: declared
  description: Register standing intents — the right tool for high-consideration, low-urgency purchases.
  name: Kit’s Deals Watches API
  slug: kitsdeals-com-watches-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/kitsdeals-com/agentic-access/kitsdeals-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kitsdeals-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/rules/kitsdeals-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kitsdeals-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/json-ld/kitsdeals-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kitsdeals-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/vocabulary/kitsdeals-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kitsdeals-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kitsdeals-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/data-model/kitsdeals-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kitsdeals-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/conventions/kitsdeals-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kitsdeals-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://api.kitsdeals.com/trust
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/errors/kitsdeals-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kitsdeals-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kitsdeals-com/conformance/kitsdeals-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kitsdeals-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kitsdeals-com/llms/kitsdeals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitsdeals-com-llms.txt
- group: other
  href: https://artifacts.apis.io/kitsdeals-com/a2a/kitsdeals-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/kitsdeals-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/kitsdeals-com/mcp/kitsdeals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kitsdeals-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kitsdeals-com/well-known/kitsdeals-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kitsdeals-com-security.txt
- group: auth
  href: https://artifacts.apis.io/kitsdeals-com/well-known/kitsdeals-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kitsdeals-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/kitsdeals-com/well-known/kitsdeals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitsdeals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kitsdeals-com/hosts/kitsdeals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kitsdeals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kitsdeals-com/vendors/kitsdeals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kitsdeals-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://api.kitsdeals.com/v1/webhooks/guide
- group: auth
  title: ''
  type: TrustCenter
  url: https://api.kitsdeals.com/trust
- group: auth
  href: https://artifacts.apis.io/kitsdeals-com/security/kitsdeals-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kitsdeals-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kitsdeals-com/security/kitsdeals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitsdeals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kitsdeals.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kitsdeals.com/docs/quickstart/
- group: docs
  title: ''
  type: APIReference
  url: https://api.kitsdeals.com/v1/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://kitsdeals.com/docs/quickstart/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kitsdeals.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kitsdeals.com/terms
created: '2026-11-13'
description: Kit’s Deals provides a free, account‑less deal‑monitoring service for AI agents and consumers. It curates real, current discounts from major retailers, vetted by a human editorial team. The platform monitors pricing across 15+ retailers using APIs, public pages, and partner data, employing AI to spot price drops and continuously re‑validating deals. Affiliate links generate commissions at no extra cost to users. The service offers feeds, webhooks, and AI‑assistant integrations to deliver deals.
image: https://kitsdeals.com/og-image.png
jsonld:
- class_count: 7
  name: Kitsdeals Com Context
  property_count: 66
  slug: kitsdeals-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.kitsdeals.com.
  name: Kit’s Deals MCP Server
  slug: kitsdeals-com-mcp-yml
modified: '2026-11-13'
name: Kit’s Deals
nav: Providers
network: true
overview: 'Kit’s Deals publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Feedback API, Search API, and Watches API. Tagged areas include Company, Deals, Artificial Intelligence, Free, and Affiliates.


  The Kit’s Deals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kit’s Deals'' developer surface includes documentation, API reference, getting-started guide, and 25 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Kit’s Deals API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: kitsdeals-com-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 54.9
    developer_ergonomics: 29.7
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kitsdeals-com/kitsdeals-com-2026-12-08T222924.png
security:
- kind: domain-security
  name: Kit’s Deals Domain Security
  slug: kitsdeals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kit’s Deals Vulnerability Disclosure
  slug: kitsdeals-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: kitsdeals-com-watches-manage
  slug: kitsdeals-com-watches-manage
  url: https://artifacts.apis.io/kitsdeals-com/skills/kitsdeals-com-watches-manage.md
slug: kitsdeals-com
tags:
- Company
- Deals
- Artificial Intelligence
- Free
- Affiliates
- Monitoring
website: https://kitsdeals.com/
---
