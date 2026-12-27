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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/trycolle-com/plans/trycolle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trycolle-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trycolle-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/trycolle-com/changelog/trycolle-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trycolle-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/trycolle-com/llms/trycolle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trycolle-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trycolle-com/well-known/trycolle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trycolle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trycolle-com/hosts/trycolle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trycolle-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycolle.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.trycolle.com/use-cases/support/
- group: auth
  title: ''
  type: Security
  url: https://www.trycolle.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycolle.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trycolle.com/guides/hand-off-work-between-ai-assistants/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trycolle.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://www.trycolle.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trycolle.com/pricing/
- group: auth
  href: https://artifacts.apis.io/trycolle-com/security/trycolle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trycolle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trycolle-com/security/trycolle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trycolle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trycolle.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://trycolle.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Colle is a collaborative platform that enables users to hand off work between Claude and ChatGPT assistants. It allows users to send briefs, contracts, bug reports, and other tasks to an assistant named James, who then receives the summary, facts, and files needed to complete the work. The service focuses on seamless AI-to-AI handoff, improving productivity for teams leveraging large language models.
image: https://www.trycolle.com/og/home.png
layout: provider
modified: '2026-11-27'
name: Colle
nav: Providers
network: true
overview: 'Colle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hand-off, Integration, and Security.


  Colle''s developer surface includes changelog, support, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Colle Plans Pricing
  plan_count: 2
  slug: trycolle-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 20.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 46.4
    operational_transparency: 23.8
  previous_composite: 22.5
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Colle Domain Security
  slug: trycolle-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Colle Vulnerability Disclosure
  slug: trycolle-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: trycolle-com
tags:
- Hand-off
- Integration
- Security
website: https://www.trycolle.com/
---
