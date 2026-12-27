---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ChurnLens Agentic Access
  operation_count: 7
  slug: churnlens-site-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://churnlens.site
  baseurl_source: declared
  conformant_ops: 1
  description: Agent-facing discovery and query endpoints (MCP, A2A, NLWeb)
  name: ChurnLens Agent API
  slug: churnlens-site-agent-api
- baseURL: https://churnlens.site
  baseurl_source: declared
  description: Lead capture
  name: ChurnLens Funnel API
  slug: churnlens-site-funnel-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/churnlens-site/capabilities/churnlens-site-capability-edges.yml
  title: ChurnLens Business Capability Map
  type: CapabilityMap
  url: capabilities/churnlens-site-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/churnlens-site/agentic-access/churnlens-site-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/churnlens-site-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/churnlens-site/plans/churnlens-site-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/churnlens-site-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/churnlens-site/rules/churnlens-site-rules.yml
  title: ''
  type: Spectral
  url: rules/churnlens-site-rules.yml
- group: design
  href: https://artifacts.apis.io/churnlens-site/vocabulary/churnlens-site-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/churnlens-site-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/churnlens-site/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/churnlens-site/security/churnlens-site-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/churnlens-site-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/churnlens-site/errors/churnlens-site-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/churnlens-site-problem-types.yml
- group: design
  href: https://artifacts.apis.io/churnlens-site/conformance/churnlens-site-conformance.yml
  title: ''
  type: Conformance
  url: conformance/churnlens-site-conformance.yml
- group: agent
  href: https://artifacts.apis.io/churnlens-site/llms/churnlens-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/churnlens-site-llms.txt
- group: other
  href: https://artifacts.apis.io/churnlens-site/a2a/churnlens-site-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/churnlens-site-a2a.yml
- group: agent
  href: https://artifacts.apis.io/churnlens-site/mcp/churnlens-site-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/churnlens-site-mcp.yml
- group: auth
  href: https://artifacts.apis.io/churnlens-site/well-known/churnlens-site-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/churnlens-site-security.txt
- group: agent
  href: https://artifacts.apis.io/churnlens-site/well-known/churnlens-site-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/churnlens-site-well-known.yml
- group: other
  href: https://artifacts.apis.io/churnlens-site/hosts/churnlens-site-hosts.yml
  title: ''
  type: Hosts
  url: hosts/churnlens-site-hosts.yml
- group: other
  href: https://artifacts.apis.io/churnlens-site/vendors/churnlens-site-vendors.yml
  title: ''
  type: Vendors
  url: vendors/churnlens-site-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://churnlens.site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://churnlens.site/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kindrat86
- group: docs
  title: ''
  type: Documentation
  url: https://churnlens.site/guides
- group: auth
  href: https://artifacts.apis.io/churnlens-site/security/churnlens-site-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/churnlens-site-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/churnlens-site/security/churnlens-site-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/churnlens-site-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://churnlens.site/
- group: commercial
  title: ''
  type: Pricing
  url: https://churnlens.site/pricing
- group: company
  title: ''
  type: About
  url: https://churnlens.site/about
- group: operate
  title: ''
  type: Contact
  url: https://churnlens.site/contact
- group: commercial
  href: https://artifacts.apis.io/churnlens-site/terms/churnlens-site-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/churnlens-site-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/churnlens-site/privacy/churnlens-site-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/churnlens-site-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/churnlens-site/eligibility/churnlens-site-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/churnlens-site-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/churnlens-site/data-license/churnlens-site-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/churnlens-site-data-license.yml
created: '2026-11-03'
description: ChurnLens provides buyer‑side SaaS due‑diligence tools. Users upload subscription CSVs and receive a human‑reviewed risk report exposing hidden churn, concentration risk, and revenue decay. The service helps investors and acquirers assess subscription‑based businesses before committing capital, delivering actionable insights to mitigate financial exposure and improve decision‑making.
image: https://churnlens.site/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at churnlens.site.
  name: ChurnLens MCP Server
  slug: churnlens-site-mcp-yml
modified: '2026-11-03'
name: ChurnLens
nav: Providers
network: true
overview: 'ChurnLens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Funnel API. Tagged areas include Software-as-a-Service, Due Diligence, Finance, Subscription, and Analytics.


  The ChurnLens catalog on APIs.io includes 1 Spectral governance ruleset.


  ChurnLens'' developer surface includes documentation, pricing, and 28 more developer resources.'
plans:
- name: ChurnLens Plans Pricing
  plan_count: 6
  slug: churnlens-site-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ChurnLens API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: churnlens-site-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 11.0
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/churnlens-site/churnlens-site-2026-12-08T200033.png
security:
- kind: domain-security
  name: ChurnLens Domain Security
  slug: churnlens-site-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ChurnLens Vulnerability Disclosure
  slug: churnlens-site-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-mcp-manifest
  slug: churnlens-site-get-mcp-manifest
  url: https://artifacts.apis.io/churnlens-site/skills/churnlens-site-get-mcp-manifest.md
slug: churnlens-site
tags:
- Software-as-a-Service
- Due Diligence
- Finance
- Subscription
- Analytics
website: https://churnlens.site/
---
