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
- description: API documented on the website but no machine‑readable contract found.
  name: Theona API
  slug: theona-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/theona-ai/plans/theona-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theona-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://theona.ai/trust
- group: agent
  href: https://artifacts.apis.io/theona-ai/llms/theona-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theona-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/theona-ai/well-known/theona-ai-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theona-ai-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/theona-ai/well-known/theona-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theona-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/theona-ai/well-known/theona-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theona-ai-app-security.txt
- group: auth
  href: https://artifacts.apis.io/theona-ai/well-known/theona-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theona-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/theona-ai/well-known/theona-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theona-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/theona-ai/hosts/theona-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theona-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/theona-ai/vendors/theona-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theona-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://theona.ai/security/
- group: auth
  href: https://artifacts.apis.io/theona-ai/security/theona-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/theona-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/theona-ai/security/theona-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theona-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theona-ai/security/theona-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theona-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theona.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://theona.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://theona.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://theona.ai/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theona.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theona.ai/privacy-policy/
coverage:
  checked: '2026-11-26'
  detail: Docs pages return HTML shells and no machine‑readable OpenAPI spec was found despite probing common spec URLs.
  evidence:
  - status: 200
    url: https://theona.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Theona provides AI‑powered agents that integrate with a team’s existing tools to automate workflows, capture knowledge, and streamline communication. By mapping conversations, meetings, and task trackers, Theona builds a dynamic process map and deploys customizable agents that handle tasks such as meeting summarization, lead qualification, and status reporting. The platform offers a free tier and enterprise pricing, supports SOC 2 Type II compliance, and emphasizes data privacy with GDPR compliance.
image: https://theona.ai/_astro/og-image.Pcf4BDBj.png
layout: provider
modified: '2026-11-26'
name: Theona
nav: Providers
network: true
overview: 'Theona is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Collaboration, Agents, and Workflows.


  Theona''s developer surface includes pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: Theona Plans Pricing
  plan_count: 5
  slug: theona-ai-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theona Domain Security
  slug: theona-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Theona Vulnerability Disclosure
  slug: theona-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Theona Trust Center
  slug: theona-ai-trust-center
  summary_line: GDPR
slug: theona-ai
tags:
- Artificial Intelligence
- Automation
- Collaboration
- Agents
- Workflows
website: https://theona.ai/
---
