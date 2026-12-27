---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coronet Arcade Agentic Access
  operation_count: 6
  slug: coronet-one-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coronet.one
  baseurl_source: declared
  description: The Confirm Checkout API from Coronet Arcade — 1 operation(s) for confirm checkout.
  name: Coronet Arcade Confirm Checkout API
  slug: coronet-one-confirm-checkout-api
- baseURL: https://coronet.one
  baseurl_source: declared
  description: The Create Checkout API from Coronet Arcade — 1 operation(s) for create checkout.
  name: Coronet Arcade Create Checkout API
  slug: coronet-one-create-checkout-api
- baseURL: https://coronet.one
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coronet Arcade — 1 operation(s) for mcp.
  name: Coronet Arcade MCP API
  slug: coronet-one-mcp-api
- baseURL: https://coronet.one
  baseurl_source: declared
  description: The Restore Purchase API from Coronet Arcade — 1 operation(s) for restore purchase.
  name: Coronet Arcade Restore Purchase API
  slug: coronet-one-restore-purchase-api
- baseURL: https://coronet.one
  baseurl_source: declared
  conformant_ops: 1
  description: The Site API from Coronet Arcade — 1 operation(s) for site.
  name: Coronet Arcade Site API
  slug: coronet-one-site-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/coronet-one/capabilities/coronet-one-capability-edges.yml
  title: Coronet Arcade Business Capability Map
  type: CapabilityMap
  url: capabilities/coronet-one-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coronet-one/agentic-access/coronet-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coronet-one-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/coronet-one/plans/coronet-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coronet-one-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/rules/coronet-one-rules.yml
  title: ''
  type: Spectral
  url: rules/coronet-one-rules.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/json-ld/coronet-one-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coronet-one-context.jsonld
- group: design
  href: https://artifacts.apis.io/coronet-one/vocabulary/coronet-one-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coronet-one-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coronet-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/data-model/coronet-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coronet-one-data-model.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/conventions/coronet-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coronet-one-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coronet-one/security/coronet-one-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/coronet-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coronet-one/authentication/coronet-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coronet-one-authentication.yml
- group: operate
  href: https://artifacts.apis.io/coronet-one/lifecycle/coronet-one-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coronet-one-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/lifecycle/coronet-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coronet-one-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/errors/coronet-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coronet-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coronet-one/conformance/coronet-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coronet-one-conformance.yml
- group: other
  href: https://artifacts.apis.io/coronet-one/overlays/coronet-one-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coronet-one-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coronet-one/llms/coronet-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coronet-one-llms.txt
- group: build
  href: https://artifacts.apis.io/coronet-one/mcp/coronet-one-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coronet-one-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coronet-one/mcp/coronet-one-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coronet-one-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coronet-one/well-known/coronet-one-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coronet-one-security.txt
- group: agent
  href: https://artifacts.apis.io/coronet-one/well-known/coronet-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coronet-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/coronet-one/hosts/coronet-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coronet-one-hosts.yml
- group: build
  href: https://artifacts.apis.io/coronet-one/integrations/coronet-one-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coronet-one-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coronet-one/vendors/coronet-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coronet-one-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://coronet.one/llms.txt
- group: company
  title: ''
  type: Website
  url: https://coronet.one/
- group: auth
  href: https://artifacts.apis.io/coronet-one/security/coronet-one-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coronet-one-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coronet-one/security/coronet-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coronet-one-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://coronet.one/connect/
- group: operate
  title: ''
  type: Support
  url: https://coronet.one/contact.html
- group: operate
  title: ''
  type: FAQ
  url: https://coronet.one/faq.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coronet.one/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coronet.one/privacy.html
- group: other
  href: https://artifacts.apis.io/coronet-one/privacy/coronet-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coronet-one-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coronet.one/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Coronet Arcade (coronet.one) is a free browser hub of thirteen daily logic, word and association puzzles (Coronet, Soluna, Circuit, Weave, Ascent, Inlay, Mini Sudoku, Nexus, Clusters, Glyph, Hive, Mosaic and Bones), each with a free daily board that rolls over at UTC midnight plus free practice, and an optional one-time Arcade Pass ($4.99 via Stripe). It is operated by Lueva Labs, based in the United States, and publishes a public, no-authentication remote MCP server at https://coronet.one/mcp so ChatGPT, Claude and Cursor can open and play the puzzles.
image: https://coronet.one/og.png
json_schemas:
- name: SiteFacts
  property_count: 6
  slug: coronet-one-site-facts
jsonld:
- class_count: 1
  name: Coronet One Context
  property_count: 6
  slug: coronet-one-context
layout: provider
mcp_servers:
- description: Remote MCP server at coronet.one.
  name: Coronet Arcade MCP servers
  slug: coronet-arcade-mcp-servers
modified: '2026-11-04'
name: Coronet Arcade
nav: Providers
network: true
overview: 'Coronet Arcade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Confirm Checkout API, Create Checkout API, MCP API, and 2 more. Tagged areas include Company, Games, Puzzles, Word Games, and Logic Puzzles.


  The Coronet Arcade catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coronet Arcade''s developer surface includes authentication, API reference, documentation, support, FAQ, and 30 more developer resources.'
plans:
- name: Coronet Arcade Plans Pricing
  plan_count: 2
  slug: coronet-one-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Coronet Arcade Rate Limits
  slug: coronet-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Coronet Arcade API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: coronet-one-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.42
  coverage:
    artifact_dirs: 29
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 51.7
    developer_ergonomics: 34.3
    discoverability: 85.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coronet Arcade Authentication
  slug: coronet-one-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coronet Arcade Domain Security
  slug: coronet-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coronet Arcade Vulnerability Disclosure
  slug: coronet-one-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: connect-mcp
  slug: coronet-one-connect-mcp
  url: https://artifacts.apis.io/coronet-one/skills/coronet-one-connect-mcp.md
- name: coronet-overview
  slug: coronet-one-coronet-overview
  url: https://artifacts.apis.io/coronet-one/skills/coronet-one-coronet-overview.md
- name: unlock-arcade-pass
  slug: coronet-one-unlock-arcade-pass
  url: https://artifacts.apis.io/coronet-one/skills/coronet-one-unlock-arcade-pass.md
slug: coronet-one
tags:
- Company
- Games
- Puzzles
- Word Games
- Logic Puzzles
- MCP
- AI Agents
website: https://coronet.one/
---
