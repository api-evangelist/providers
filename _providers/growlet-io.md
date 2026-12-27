---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Growlet Agentic Access
  operation_count: 7
  slug: growlet-io-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) exposing the same read-only Growlet data as tools for AI assistants and agents; no key or sign-in.
  name: Growlet MCP Server
  slug: growlet-mcp-server
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Benchmarks API from Growlet, for benchmarks.
  name: Growlet Benchmarks API
  slug: growlet-io-benchmarks-api
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Ideas API from Growlet, for ideas.
  name: Growlet Ideas API
  slug: growlet-io-ideas-api
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Startups API from Growlet, for startups.
  name: Growlet Startups API
  slug: growlet-io-startups-api
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Stats API from Growlet, for stats.
  name: Growlet Stats API
  slug: growlet-io-stats-api
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Verification Guide API from Growlet, for verification guide.
  name: Growlet Verification Guide API
  slug: growlet-io-verification-guide-api
- baseURL: https://growlet.io
  baseurl_source: declared
  description: The Verified API from Growlet, for verified.
  name: Growlet Verified API
  slug: growlet-io-verified-api
artifact_total: 17
common:
- group: build
  href: https://artifacts.apis.io/growlet-io/integrations/growlet-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/growlet-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/growlet-io/agentic-access/growlet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growlet-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/growlet-io/rate-limits/growlet-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/growlet-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/growlet-io/plans/growlet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growlet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/rules/growlet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/growlet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/json-ld/growlet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/growlet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/growlet-io/vocabulary/growlet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/growlet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/growlet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/data-model/growlet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growlet-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/conventions/growlet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growlet-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/lifecycle/growlet-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/growlet-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/errors/growlet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growlet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/growlet-io/conformance/growlet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growlet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/growlet-io/llms/growlet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growlet-io-llms.txt
- group: build
  href: https://artifacts.apis.io/growlet-io/mcp/growlet-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/growlet-io-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/growlet-io/well-known/growlet-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/growlet-io-security.txt
- group: agent
  href: https://artifacts.apis.io/growlet-io/well-known/growlet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growlet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/growlet-io/hosts/growlet-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/growlet-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/growlet-io/vendors/growlet-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/growlet-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/growlet-io/security/growlet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/growlet-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/growlet-io/security/growlet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growlet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growlet.io/
- group: docs
  title: ''
  type: Documentation
  url: https://growlet.io/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://growlet.io/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://growlet.io/contact
- group: operate
  title: ''
  type: FAQ
  url: https://growlet.io/faq
- group: start
  title: ''
  type: Login
  url: https://growlet.io/login
- group: start
  title: ''
  type: SignUp
  url: https://growlet.io/claim
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growlet.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growlet.io/terms
- group: auth
  title: ''
  type: Security
  url: https://growlet.io/security
- group: company
  title: ''
  type: About
  url: https://growlet.io/about
- group: company
  title: ''
  type: Partners
  url: https://growlet.io/partners
created: '2026-12-25'
description: Growlet (growlet.io), a Helisys company, verifies startup revenue directly with the payment provider -- read-only Stripe, Paddle or Paystack keys, or a payout statement reviewed by a person -- and shows it on a free public profile for founders in every country and the investors, accelerators and communities who back them. It publishes a free, keyless, read-only JSON API and a remote MCP server exposing startup search, verified revenue leaderboards, revenue benchmarks and sourced startup ideas.
image: https://growlet.io/apple-touch-icon.png
jsonld:
- class_count: 1
  name: Growlet Io Context
  property_count: 3
  slug: growlet-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at growlet.io over streamable HTTP; 7 tools listed.
  name: Growlet MCP server
  slug: growlet
modified: '2026-12-25'
name: Growlet
nav: Providers
network: true
overview: 'Growlet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Benchmarks API, Ideas API, Startups API, and 4 more. Tagged areas include Company, Startups, Revenue Verification, Investor, and Benchmarks.


  The Growlet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Growlet''s developer surface includes documentation, getting-started guide, support, FAQ, signup flow, and 28 more developer resources.'
plans:
- name: Growlet Plans Pricing
  plan_count: 2
  slug: growlet-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 3
  name: Growlet Rate Limits
  slug: growlet-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Growlet API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: growlet-io-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.3
      score: 28.7
      weight: 0.15
    base: 44.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 57.0
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Growlet Domain Security
  slug: growlet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Growlet Vulnerability Disclosure
  slug: growlet-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: growlet-explore-verified
  slug: growlet-io-explore-verified
  url: https://artifacts.apis.io/growlet-io/skills/growlet-io-explore-verified.md
- name: growlet-research-startup
  slug: growlet-io-research-startup
  url: https://artifacts.apis.io/growlet-io/skills/growlet-io-research-startup.md
slug: growlet-io
tags:
- Company
- Startups
- Revenue Verification
- Investor
- Benchmarks
- MCP
- Open Data
website: https://growlet.io/
---
