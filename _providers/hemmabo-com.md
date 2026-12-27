---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hemmabo Agentic Access
  operation_count: 1
  slug: hemmabo-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: The Federation API from Hemmabo — 1 operation(s) for federation.
  name: Hemmabo Federation API
  slug: hemmabo-com-federation-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/hemmabo-com/agentic-access/hemmabo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hemmabo-com-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hemmabo.com/security
- group: commercial
  href: https://artifacts.apis.io/hemmabo-com/plans/hemmabo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hemmabo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hemmabo-com/rules/hemmabo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hemmabo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hemmabo-com/vocabulary/hemmabo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hemmabo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hemmabo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hemmabo-com/conformance/hemmabo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hemmabo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hemmabo-com/llms/hemmabo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemmabo-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hemmabo-com/a2a/hemmabo-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hemmabo-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/hemmabo-com/mcp/hemmabo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hemmabo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hemmabo-com/well-known/hemmabo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hemmabo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/hemmabo-com/well-known/hemmabo-com-hemmabo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hemmabo-com-hemmabo-security.txt
- group: agent
  href: https://artifacts.apis.io/hemmabo-com/well-known/hemmabo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hemmabo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hemmabo-com/hosts/hemmabo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemmabo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hemmabo-com/vendors/hemmabo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemmabo-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hemmabo.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HemmaBo-se
- group: auth
  href: https://artifacts.apis.io/hemmabo-com/security/hemmabo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hemmabo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hemmabo-com/security/hemmabo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemmabo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hemmabo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hemmabo.com/developers
- group: company
  title: ''
  type: Blog
  url: https://www.hemmabo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hemmabo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hemmabo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hemmabo.com/privacy
created: '2026-11-11'
description: Hemmabo provides vacation rental software that enables property owners to run their own booking website. The platform offers signed stay offers on the host’s own domain, handling pricing, availability, and terms of stay. It includes features for hosts, subscriptions, guest management, and integrates with APIs for pricing and booking. Hemmabo aims to give owners full control over their rental business with a customizable, self‑hosted solution.
image: https://www.hemmabo.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hemmabo.com.
  name: Hemmabo MCP Server
  slug: hemmabo-com-mcp-yml
modified: '2026-11-11'
name: Hemmabo
nav: Providers
network: true
overview: 'Hemmabo is listed with 1 API on the [APIs.io](https://apis.io/) network: Federation API. Tagged areas include Vacation Rentals, Software, Booking, Software-as-a-Service, and Property Management.


  The Hemmabo catalog on APIs.io includes 1 Spectral governance ruleset.


  Hemmabo''s developer surface includes documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Hemmabo Plans Pricing
  plan_count: 1
  slug: hemmabo-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Hemmabo API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: hemmabo-com-rules
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.76
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 12.8
    developer_ergonomics: 17.9
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hemmabo-com/hemmabo-com-2026-12-08T214348.png
security:
- kind: domain-security
  name: Hemmabo Domain Security
  slug: hemmabo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hemmabo Vulnerability Disclosure
  slug: hemmabo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hemmabo-com
tags:
- Vacation Rentals
- Software
- Booking
- Software-as-a-Service
- Property Management
website: https://www.hemmabo.com/
---
