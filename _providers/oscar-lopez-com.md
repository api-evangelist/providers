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
    agent_card: near-conformant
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: oscar-lopez-com Agentic Access
  operation_count: 6
  slug: oscar-lopez-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Daily source-cited Argentina food and beverage price index dataset.
  name: Argentina Food & Beverage Price Index API
  slug: price-index-api
- description: Source-cited record of how AI products handle your data.
  name: AI Vendor Data-Trust Index API
  slug: ai-trust-index-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/oscar-lopez-com/mcp/oscar-lopez-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/oscar-lopez-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oscar-lopez-com/agentic-access/oscar-lopez-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oscar-lopez-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/oscar-lopez-com/plans/oscar-lopez-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oscar-lopez-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oscar-lopez-com/rules/oscar-lopez-com-rules.yml
  title: ''
  type: Spectral
  url: rules/oscar-lopez-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/oscar-lopez-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/oscar-lopez-com/changelog/oscar-lopez-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oscar-lopez-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/oscar-lopez-com/conformance/oscar-lopez-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oscar-lopez-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oscar-lopez-com/llms/oscar-lopez-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oscar-lopez-com-llms.txt
- group: other
  href: https://artifacts.apis.io/oscar-lopez-com/a2a/oscar-lopez-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/oscar-lopez-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/oscar-lopez-com/well-known/oscar-lopez-com-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oscar-lopez-com-data-security.txt
- group: agent
  href: https://artifacts.apis.io/oscar-lopez-com/well-known/oscar-lopez-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oscar-lopez-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oscar-lopez-com/hosts/oscar-lopez-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oscar-lopez-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/oscar-lopez-com/vendors/oscar-lopez-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oscar-lopez-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oscar-lopez-com/security/oscar-lopez-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oscar-lopez-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oscar-lopez.com/
created: '2026-10-29'
description: Oscar E. López, Ph.D. is an academic researcher and lecturer at the University of Massachusetts Amherst, specializing in information systems, business intelligence, data analytics, artificial intelligence in business, and online privacy. This site serves as his professional profile, showcasing his research interests, publications, and academic contributions. While listed as a company stub in the API Evangelist network, the entity primarily represents an individual scholar rather than a commercial organization, providing insight into his expertise and academic activities.
layout: provider
modified: '2026-10-29'
name: oscar-lopez-com
nav: Providers
network: true
overview: 'oscar-lopez-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Academic, Researcher, Information-Systems, Data Analytics, and Artificial Intelligence.


  The oscar-lopez-com catalog on APIs.io includes 1 Spectral governance ruleset.


  oscar-lopez-com''s developer surface includes changelog and 14 more developer resources.'
plans:
- name: oscar-lopez-com Plans Pricing
  plan_count: 2
  slug: oscar-lopez-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: oscar-lopez-com Rate Limits
  slug: oscar-lopez-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: oscar-lopez-com API Rules
  rule_count: 5
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 1
  slug: oscar-lopez-com-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 18.4
      score: 10.5
      weight: 0.15
    base: 18.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 71.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/oscar-lopez-com/oscar-lopez-com-2026-11-03T140741.png
security:
- kind: domain-security
  name: oscar-lopez-com Domain Security
  slug: oscar-lopez-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: ai-trust-index-api
  slug: oscar-lopez-com-ai-trust-index-api
  url: https://artifacts.apis.io/oscar-lopez-com/skills/oscar-lopez-com-ai-trust-index-api.md
- name: price-index-api
  slug: oscar-lopez-com-price-index-api
  url: https://artifacts.apis.io/oscar-lopez-com/skills/oscar-lopez-com-price-index-api.md
slug: oscar-lopez-com
tags:
- Academic
- Researcher
- Information-Systems
- Data Analytics
- Artificial Intelligence
website: https://oscar-lopez.com/
---
