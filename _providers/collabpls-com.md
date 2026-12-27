---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CollabPls Agentic Access
  operation_count: 10
  slug: collabpls-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Streamable HTTP MCP server advertised at /.well-known/mcp and /.well-known/mcp/server-card.json, exposing search_creators, list_schedule, find_overlaps, inventory_snapshot, get_profile, list_open_call
  name: CollabPls MCP Server
  slug: collabpls-mcp
- baseURL: https://collabpls.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Agent API from CollabPls — 10 operation(s) for agent.
  name: CollabPls Agent API
  slug: collabpls-com-agent-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/collabpls-com/agentic-access/collabpls-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/collabpls-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/collabpls-com/plans/collabpls-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/collabpls-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/collabpls-com/rules/collabpls-com-rules.yml
  title: ''
  type: Spectral
  url: rules/collabpls-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/collabpls-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/collabpls-com/conventions/collabpls-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/collabpls-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/collabpls-com/errors/collabpls-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/collabpls-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/collabpls-com/conformance/collabpls-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/collabpls-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/collabpls-com/overlays/collabpls-com-agent-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/collabpls-com-agent-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/collabpls-com/llms/collabpls-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collabpls-com-llms.txt
- group: build
  href: https://artifacts.apis.io/collabpls-com/mcp/collabpls-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/collabpls-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/collabpls-com/mcp/collabpls-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/collabpls-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/collabpls-com/well-known/collabpls-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collabpls-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/collabpls-com/hosts/collabpls-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collabpls-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/collabpls-com/vendors/collabpls-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collabpls-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://collabpls.com/
- group: auth
  href: https://artifacts.apis.io/collabpls-com/security/collabpls-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collabpls-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://collabpls.com/for-agents
- group: company
  title: ''
  type: Blog
  url: https://collabpls.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collabpls.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collabpls.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://collabpls.com/trust
- group: other
  title: ''
  type: X
  url: https://x.com/CollabPls_
- group: commercial
  href: https://artifacts.apis.io/collabpls-com/terms/collabpls-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collabpls-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collabpls-com/privacy/collabpls-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collabpls-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collabpls-com/eligibility/collabpls-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collabpls-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collabpls-com/ai-preferences/collabpls-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collabpls-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collabpls-com/data-license/collabpls-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collabpls-com-data-license.yml
created: '2026-11-04'
description: CollabPls is a free, safe-for-work creator networking platform and schedule that helps adult content creators on OnlyFans, Fansly, ManyVids, Chaturbate and Clips4Sale find verified collaboration partners for photo shoots, video, livestreams and content swaps. Founded in 2025, it shows which creators are based in or traveling to each US city and when they are open to collaborate, with X-verified blue checks, optional Stripe Identity ID checks, self-reported testing dates, mutual-interest DMs and incident reporting. It publishes an MCP server (Streamable HTTP) and an agent REST API for AI agents.
image: https://collabpls.com/og-image.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server published by CollabPls: read-only SFW creator collaboration discovery (creators, schedule windows, overlaps, open calls, city events) plus CC0 legal templates. No emails or '
  name: CollabPls MCP Server
  slug: collabpls-mcp-server
modified: '2026-11-04'
name: CollabPls
nav: Providers
network: true
overview: 'CollabPls publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API, and 1 more. Tagged areas include Company, Creator Economy, Marketplace, Collaboration, and Scheduling.


  The CollabPls catalog on APIs.io includes 1 Spectral governance ruleset.


  CollabPls'' developer surface includes documentation, engineering blog, and 25 more developer resources.'
plans:
- name: CollabPls Plans Pricing
  plan_count: 1
  slug: collabpls-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: CollabPls Rate Limits
  slug: collabpls-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: CollabPls API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: collabpls-com-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 43.3
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CollabPls Authentication
  slug: collabpls-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CollabPls Domain Security
  slug: collabpls-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: browse-open-collab-calls
  slug: collabpls-com-browse-open-collab-calls
  url: https://artifacts.apis.io/collabpls-com/skills/collabpls-com-browse-open-collab-calls.md
- name: fetch-a-legal-template
  slug: collabpls-com-fetch-a-legal-template
  url: https://artifacts.apis.io/collabpls-com/skills/collabpls-com-fetch-a-legal-template.md
- name: find-collab-partners-in-a-city
  slug: collabpls-com-find-collab-partners-in-a-city
  url: https://artifacts.apis.io/collabpls-com/skills/collabpls-com-find-collab-partners-in-a-city.md
slug: collabpls-com
tags:
- Company
- Creator Economy
- Marketplace
- Collaboration
- Scheduling
- Social Network
- MCP
- Agents
website: https://collabpls.com/
---
