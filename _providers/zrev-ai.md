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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/zrev-ai/security/zrev-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zrev-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/zrev-ai/llms/zrev-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zrev-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/zrev-ai/well-known/zrev-ai-zrev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zrev-ai-zrev-security.txt
- group: auth
  href: https://artifacts.apis.io/zrev-ai/well-known/zrev-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zrev-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/zrev-ai/well-known/zrev-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zrev-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/zrev-ai/hosts/zrev-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zrev-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/zrev-ai/vendors/zrev-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zrev-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zrev-ai/security/zrev-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zrev-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zrev-ai/security/zrev-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zrev-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zrev.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zrev.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zrev.ai/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://www.zrev.ai/faq
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://zrev.ai/
  reason: no-developer-program
  state: none
created: '2026-11-29'
description: zRev AI provides AI‑powered revenue and go‑to‑market consulting for B2B software companies. Their services include AI implementation, GTM strategy, revenue‑operations automation, and due‑diligence checklists. They help clients increase pipeline velocity, reduce CAC, and embed AI into sales and marketing stacks, offering tools like ROI calculators and leak detectors.
image: https://www.zrev.ai/og/og-home.jpg?v=2
layout: provider
modified: '2026-11-29'
name: zRev AI
nav: Providers
network: true
overview: 'zRev AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Revenue, Go-To-Market, and B2B.


  zRev AI''s developer surface includes FAQ and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zRev AI Domain Security
  slug: zrev-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: zRev AI Vulnerability Disclosure
  slug: zrev-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zrev-ai
tags:
- Artificial Intelligence
- Consulting
- Revenue
- Go-To-Market
- B2B
website: https://www.zrev.ai/
---
