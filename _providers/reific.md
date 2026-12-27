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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/reific/llms/reific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reific-llms.txt
- group: other
  href: https://artifacts.apis.io/reific/hosts/reific-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reific-hosts.yml
- group: other
  href: https://artifacts.apis.io/reific/vendors/reific-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reific-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://reific.co/trust
- group: auth
  title: ''
  type: Security
  url: https://reific.co/security
- group: auth
  href: https://artifacts.apis.io/reific/security/reific-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reific-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reific/security/reific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reific.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reific.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reific.co/terms
- group: other
  title: ''
  type: Subprocessors
  url: https://reific.co/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://reific.co/data-requests
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://reific.co/privacy
coverage:
  checked: '2026-12-23'
  detail: Reific sells its RL environments to AI labs through "Request samples" and researcher calls; its llms.txt, sitemap, /for-agents page and /evidence.json name no API, SDK or developer docs, and reific.co/docs and reific.co/api return 404.
  evidence:
  - status: 200
    url: https://reific.co/llms.txt
  - status: 200
    url: https://reific.co/for-agents
  - status: 200
    url: https://reific.co/evidence.json
  - status: 404
    url: https://reific.co/docs
  - status: 404
    url: https://reific.co/api
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Reific (Reific, Inc., a Delaware corporation with a Lithuanian subsidiary, Reific, UAB) is a Y Combinator-backed company that builds reinforcement learning environments for reasoning over time, sold to the frontier labs that train agents. Its Timestep environments cover personal agents (Timestep-Assist), industry (Timestep-Ops) and science and compute (Timestep-Lab), built from real operating records that arrive on a clock and graded against what the data later show. It publishes a public model leaderboard and research, and serves agent-readable llms.txt and evidence.json files, but offers no public developer API.
image: https://reific.co/opengraph-image.png?opengraph-image.41tq2vxsrg7ym.png?dpl=a76ec3425264af32cbff6dface66866053242219
layout: provider
modified: '2026-12-23'
name: Reific
nav: Providers
network: true
overview: Reific is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Training Data, Time Series, Industrial AI, Personal AI, and Privacy.
plans:
- name: Reific Plans Pricing
  plan_count: 0
  slug: reific-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Reific Rate Limits
  slug: reific-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 11.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reific Domain Security
  slug: reific-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reific Vulnerability Disclosure
  slug: reific-vulnerability-disclosure
  summary_line: no policy recorded
slug: reific
tags:
- AI Training Data
- Time Series
- Industrial AI
- Personal AI
- Privacy
website: https://reific.co/
---
