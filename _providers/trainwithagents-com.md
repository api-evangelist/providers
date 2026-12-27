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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Train With Agents provides an AI-powered platform but does not expose a public developer API.
  name: Train With Agents API
  slug: train-with-agents-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/trainwithagents-com/changelog/trainwithagents-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trainwithagents-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trainwithagents-com/security/trainwithagents-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trainwithagents-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trainwithagents-com/llms/trainwithagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trainwithagents-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/trainwithagents-com/well-known/trainwithagents-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trainwithagents-com-security.txt
- group: agent
  href: https://artifacts.apis.io/trainwithagents-com/well-known/trainwithagents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trainwithagents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trainwithagents-com/hosts/trainwithagents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trainwithagents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trainwithagents-com/vendors/trainwithagents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trainwithagents-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trainwithagents.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trainwithagents.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://trainwithagents.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://trainwithagents.com/blog/
- group: auth
  href: https://artifacts.apis.io/trainwithagents-com/security/trainwithagents-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trainwithagents-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trainwithagents-com/security/trainwithagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainwithagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trainwithagents.com/
coverage:
  checked: '2026-11-27'
  detail: No public API documentation or machine-readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://trainwithagents.com/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: Train With Agents offers an AI-powered platform that automates repetitive tasks by allowing users to delegate work to AI agents. The service provides a 7‑day AI camp, a marketplace of agents, and integrations that let businesses offload routine jobs, boosting productivity and freeing human time for higher‑value work. It targets developers, teams, and enterprises seeking to embed AI assistants into their workflows.
image: https://trainwithagents.com/brand/trainwithagents/og.png
layout: provider
modified: '2026-11-26'
name: Train With Agents
nav: Providers
network: true
overview: 'Train With Agents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents and One‑time payment.


  Train With Agents'' developer surface includes changelog, engineering blog, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 19.5
      score: 25.1
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Train With Agents Domain Security
  slug: trainwithagents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Train With Agents Vulnerability Disclosure
  slug: trainwithagents-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trainwithagents-com
tags:
- AI Agents
- One‑time payment
website: https://trainwithagents.com/
---
