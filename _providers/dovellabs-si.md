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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 6.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/dovellabs-si/plans/dovellabs-si-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dovellabs-si-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/dovellabs-si/cli/dovellabs-si-cli.yml
  title: ''
  type: CLI
  url: cli/dovellabs-si-cli.yml
- group: other
  href: https://artifacts.apis.io/dovellabs-si/hosts/dovellabs-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dovellabs-si-hosts.yml
- group: build
  href: https://artifacts.apis.io/dovellabs-si/integrations/dovellabs-si-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dovellabs-si-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dovellabs-si/vendors/dovellabs-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dovellabs-si-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dovellabs-si/security/dovellabs-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dovellabs-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dovellabs.si/
- group: commercial
  title: ''
  type: Pricing
  url: https://dovellabs.si/darwin#pricing
- group: other
  title: Darwin
  type: Product
  url: https://dovellabs.si/darwin
- group: other
  title: Stella
  type: Product
  url: https://dovellabs.si/stella
- group: other
  title: ''
  type: Email
  url: mailto:hello@dovellab.com
created: '2026-11-06'
description: Dovel Labs (dovellabs.si) is a software lab that builds developer tools to make software change visible, testable and manageable while teams stay in control. Its first product, Darwin, monitors API and SDK provider changes 24/7, maps affected usages in a repository, runs validation checks and opens a pull request for human review; it is distributed as an npm CLI (@darwin/darwin) with GitHub, MCP and VS Code integrations. Its second product, Stella, is a 'black box for AI agents' that runs an agent in a sealed container and records what it actually did in a hash-chained, Ed25519-signed log. Public docs, terms and privacy are requested by email rather than published as pages.
image: https://dovellabs.si/opengraph-image?ab2640f075a1f710
layout: provider
modified: '2026-11-06'
name: Dovel Labs
nav: Providers
network: true
overview: 'Dovel Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, API Change Monitoring, SDK Migration, and AI Agents.


  Dovel Labs'' developer surface includes CLI, pricing, and 9 more developer resources.'
plans:
- name: Dovel Labs Plans Pricing
  plan_count: 3
  slug: dovellabs-si-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Dovel Labs Rate Limits
  slug: dovellabs-si-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dovel Labs Domain Security
  slug: dovellabs-si-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dovellabs-si
tags:
- Company
- Developer Tools
- API Change Monitoring
- SDK Migration
- AI Agents
- Agent Observability
- Pull Request Automation
website: https://dovellabs.si/
---
