---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Intakra Agentic Access
  operation_count: 3
  slug: intakra-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://intakra.com
  baseurl_source: declared
  description: The Accounts API from Intakra — 1 operation(s) for accounts.
  name: Intakra Accounts API
  slug: intakra-com-accounts-api
- baseURL: https://intakra.com
  baseurl_source: declared
  description: The Brief API from Intakra — 1 operation(s) for brief.
  name: Intakra Brief API
  slug: intakra-com-brief-api
- baseURL: https://intakra.com
  baseurl_source: declared
  description: The Opportunities API from Intakra — 1 operation(s) for opportunities.
  name: Intakra Opportunities API
  slug: intakra-com-opportunities-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/intakra-com/capabilities/intakra-com-capability-edges.yml
  title: Intakra Business Capability Map
  type: CapabilityMap
  url: capabilities/intakra-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intakra-com/agentic-access/intakra-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intakra-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/intakra-com/plans/intakra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intakra-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/intakra-com/rules/intakra-com-rules.yml
  title: ''
  type: Spectral
  url: rules/intakra-com-rules.yml
- group: design
  href: https://artifacts.apis.io/intakra-com/errors/intakra-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intakra-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intakra-com/conformance/intakra-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intakra-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intakra-com/llms/intakra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intakra-com-llms.txt
- group: other
  href: https://artifacts.apis.io/intakra-com/a2a/intakra-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/intakra-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/intakra-com/mcp/intakra-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/intakra-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/intakra-com/mcp/intakra-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/intakra-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/intakra-com/well-known/intakra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intakra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/intakra-com/hosts/intakra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intakra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/intakra-com/vendors/intakra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intakra-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://intakra.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intakra.com/terms
- group: operate
  title: ''
  type: Support
  url: https://intakra.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intakra.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://intakra.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://intakra.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://intakra.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://intakra.com/guides
- group: auth
  href: https://artifacts.apis.io/intakra-com/authentication/intakra-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intakra-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/intakra-com/security/intakra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intakra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intakra.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://intakra.com/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Intakra provides B2B buying signals and account monitoring, surfacing changes that matter to sales and marketing teams. It offers a platform that tracks company activities, funding events, and other triggers, helping users prioritize accounts and improve outreach effectiveness.
image: https://intakra.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at intakra.com.
  name: Intakra MCP Server
  slug: intakra-com-mcp-yml
modified: '2026-11-12'
name: Intakra
nav: Providers
network: true
overview: 'Intakra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Accounts API, Brief API, and Opportunities API. Tagged areas include B2B, Sales, Marketing, Account Monitoring, and Buying Signals.


  The Intakra catalog on APIs.io includes 1 Spectral governance ruleset.


  Intakra''s developer surface includes support, pricing, documentation, authentication, and 21 more developer resources.'
plans:
- name: Intakra Plans Pricing
  plan_count: 4
  slug: intakra-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Intakra API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: intakra-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 45.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 31.9
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/intakra-com/intakra-com-2026-12-08T220845.png
security:
- kind: authentication
  name: Intakra Authentication
  slug: intakra-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Intakra Domain Security
  slug: intakra-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: intakra-com
tags:
- B2B
- Sales
- Marketing
- Account Monitoring
- Buying Signals
website: https://intakra.com/
---
