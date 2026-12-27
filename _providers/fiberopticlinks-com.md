---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OPTYRON Fiber Tether Calculators Agentic Access
  operation_count: 14
  slug: fiberopticlinks-com-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- description: Remote MCP server reached over JSON-RPC at /api/mcp. An anonymous tools/list call on 2026-12-24 returned 16 tools, among them calculate_optical_link_budget, choose_fiber_spool, plan_fiber_order, compa
  name: OPTYRON Fiber Tether MCP Server
  slug: mcp-server
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The calculators API from OPTYRON Fiber Tether Calculators, for calculators.
  name: OPTYRON Fiber Tether Calculators Calculators API
  slug: fiberopticlinks-com-calculators-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Fiber Spec.json API from OPTYRON Fiber Tether Calculators, for fiber spec.json.
  name: OPTYRON Fiber Tether Calculators Fiber Spec.json API
  slug: fiberopticlinks-com-fiber-spec-json-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Markdown API from OPTYRON Fiber Tether Calculators, for markdown.
  name: OPTYRON Fiber Tether Calculators Markdown API
  slug: fiberopticlinks-com-markdown-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Mcp API from OPTYRON Fiber Tether Calculators, for mcp.
  name: OPTYRON Fiber Tether Calculators MCP API
  slug: fiberopticlinks-com-mcp-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Otdr Verification.json API from OPTYRON Fiber Tether Calculators, for otdr verification.json.
  name: OPTYRON Fiber Tether Calculators Otdr Verification.json API
  slug: fiberopticlinks-com-otdr-verification-json-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Products.json API from OPTYRON Fiber Tether Calculators, for products.json.
  name: OPTYRON Fiber Tether Calculators Products.json API
  slug: fiberopticlinks-com-products-json-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Quote Options.json API from OPTYRON Fiber Tether Calculators, for quote options.json.
  name: OPTYRON Fiber Tether Calculators Quote Options.json API
  slug: fiberopticlinks-com-quote-options-json-api
- baseURL: https://www.fiberopticlinks.com
  baseurl_source: declared
  description: The Rfq API from OPTYRON Fiber Tether Calculators, for rfq.
  name: OPTYRON Fiber Tether Calculators Rfq API
  slug: fiberopticlinks-com-rfq-api
artifact_total: 20
common:
- group: build
  href: https://artifacts.apis.io/fiberopticlinks-com/integrations/fiberopticlinks-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fiberopticlinks-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/fiberopticlinks-com/agentic-access/fiberopticlinks-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiberopticlinks-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fiberopticlinks-com/rate-limits/fiberopticlinks-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiberopticlinks-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiberopticlinks-com/plans/fiberopticlinks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiberopticlinks-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/rules/fiberopticlinks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fiberopticlinks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/vocabulary/fiberopticlinks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fiberopticlinks-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fiberopticlinks-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/fiberopticlinks-com/cli/fiberopticlinks-com-cli.yml
  title: ''
  type: CLI
  url: cli/fiberopticlinks-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/fiberopticlinks-com/changelog/fiberopticlinks-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fiberopticlinks-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/conventions/fiberopticlinks-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fiberopticlinks-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/fiberopticlinks-com/sandbox/fiberopticlinks-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fiberopticlinks-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/lifecycle/fiberopticlinks-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fiberopticlinks-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/errors/fiberopticlinks-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fiberopticlinks-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fiberopticlinks-com/conformance/fiberopticlinks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fiberopticlinks-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/fiberopticlinks-com/overlays/fiberopticlinks-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fiberopticlinks-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fiberopticlinks-com/llms/fiberopticlinks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiberopticlinks-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fiberopticlinks-com/a2a/fiberopticlinks-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fiberopticlinks-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/fiberopticlinks-com/mcp/fiberopticlinks-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fiberopticlinks-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fiberopticlinks-com/mcp/fiberopticlinks-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fiberopticlinks-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fiberopticlinks-com/well-known/fiberopticlinks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fiberopticlinks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fiberopticlinks-com/hosts/fiberopticlinks-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fiberopticlinks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiberopticlinks-com/vendors/fiberopticlinks-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fiberopticlinks-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/fiberopticlinks-com/packages/fiberopticlinks-com-packages.yml
  title: ''
  type: SDKs
  url: packages/fiberopticlinks-com-packages.yml
- group: build
  href: https://artifacts.apis.io/fiberopticlinks-com/packages/fiberopticlinks-com-packages.yml
  title: ''
  type: Packages
  url: packages/fiberopticlinks-com-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.fiberopticlinks.com/media/videos/06-Cable-Line-and-Spool-Assembly-v2.mp4
- group: auth
  href: https://artifacts.apis.io/fiberopticlinks-com/security/fiberopticlinks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiberopticlinks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fiberopticlinks.com/tools/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fiberopticlinks.com/tools/#api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiberopticlinks.com/privacy/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/zbl1998-sdjn/rov-fiber-tether-tools
- group: auth
  title: ''
  type: Compliance
  url: https://www.fiberopticlinks.com/compliance/
created: '2026-12-24'
description: OPTYRON Fiber Tether Calculators are free, read-only engineering calculators published by OPTYRON (operated by Jinan Shenyu International Trade Co., Ltd.), a supplier of fiber optic tether spools, subsea tether canisters and optical transceivers for ground robots, pipe crawlers and ROVs. The calculators cover optical link budget and fiber loss, cable pull and drag, fiber length to order, spool fit, battery range and loss-reading checks, and are exposed as keyless JSON endpoints under /api/calc/ with an OpenAPI description and a remote MCP server.
image: https://www.fiberopticlinks.com/media/og-optyron-v2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.fiberopticlinks.com over streamable HTTP; 16 tools listed.
  name: OPTYRON fiber tether tools (MCP)
  slug: com-fiberopticlinks-fiber-tether-tools
modified: '2026-12-24'
name: OPTYRON Fiber Tether Calculators
nav: Providers
network: true
overview: 'OPTYRON Fiber Tether Calculators publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Calculators API, Fiber Spec.json API, Markdown API, and 6 more. Tagged areas include Company, Fiber Optics, Calculators, Robotics, and ROV.


  The OPTYRON Fiber Tether Calculators catalog on APIs.io includes 1 Spectral governance ruleset.


  OPTYRON Fiber Tether Calculators'' developer surface includes CLI, changelog, sandbox, documentation, and 27 more developer resources.'
plans:
- name: OPTYRON Fiber Tether Calculators Plans Pricing
  plan_count: 1
  slug: fiberopticlinks-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: OPTYRON Fiber Tether Calculators Rate Limits
  slug: fiberopticlinks-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: OPTYRON Fiber Tether Calculators API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: fiberopticlinks-com-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 20.4
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.79
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 53.9
    developer_ergonomics: 34.3
    discoverability: 86.7
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OPTYRON Fiber Tether Calculators Authentication
  slug: fiberopticlinks-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OPTYRON Fiber Tether Calculators Domain Security
  slug: fiberopticlinks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: check-link-budget
  slug: fiberopticlinks-com-check-link-budget
  url: https://artifacts.apis.io/fiberopticlinks-com/skills/fiberopticlinks-com-check-link-budget.md
- name: check-patch-cord
  slug: fiberopticlinks-com-check-patch-cord
  url: https://artifacts.apis.io/fiberopticlinks-com/skills/fiberopticlinks-com-check-patch-cord.md
- name: plan-tether-run
  slug: fiberopticlinks-com-plan-tether-run
  url: https://artifacts.apis.io/fiberopticlinks-com/skills/fiberopticlinks-com-plan-tether-run.md
- name: request-quote
  slug: fiberopticlinks-com-request-quote
  url: https://artifacts.apis.io/fiberopticlinks-com/skills/fiberopticlinks-com-request-quote.md
slug: fiberopticlinks-com
tags:
- Company
- Fiber Optics
- Calculators
- Robotics
- ROV
- Engineering
- Telecommunications
- MCP
website: https://www.fiberopticlinks.com/tools/
---
