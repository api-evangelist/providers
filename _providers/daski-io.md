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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Daski platform providing service outcomes
  name: Daski API
  slug: daski-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/daski-io/conformance/daski-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daski-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daski-io/llms/daski-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daski-io-llms.txt
- group: other
  href: https://artifacts.apis.io/daski-io/hosts/daski-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/daski-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/daski-io/vendors/daski-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/daski-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daski.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daski.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/daski-io
- group: auth
  href: https://artifacts.apis.io/daski-io/security/daski-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daski-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://daski.io/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://daski.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://daski.io/.well-known/skills/index.json
created: '2026-11-04'
description: Daski is a curated procurement marketplace for AI agents, offering services to discover, evaluate, buy, and manage domains, mailboxes, and company formation. It connects AI agents with essential digital infrastructure, providing a seamless platform for acquiring and managing online assets.
image: https://daski.io/assets/social/daski-card.png
layout: provider
modified: '2026-11-04'
name: Daski
nav: Providers
network: true
overview: Daski is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, AI Agents, Mailbox Services, and Business Formation.
random_paper: 25
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Daski Domain Security
  slug: daski-io-domain-security
  summary_line: TLSv1.3
slug: daski-io
tags:
- Marketplace
- AI Agents
- Mailbox Services
- Business Formation
website: https://daski.io/
---
