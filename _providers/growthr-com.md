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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/growthr-com/plans/growthr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growthr-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://growthr.com/privacy
- group: agent
  href: https://artifacts.apis.io/growthr-com/llms/growthr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growthr-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/growthr-com/well-known/growthr-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/growthr-com-security.txt
- group: agent
  href: https://artifacts.apis.io/growthr-com/well-known/growthr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growthr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/growthr-com/hosts/growthr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growthr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/growthr-com/vendors/growthr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growthr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growthr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growthr.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://growthr.com/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Growthr
- group: auth
  href: https://artifacts.apis.io/growthr-com/security/growthr-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/growthr-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/growthr-com/security/growthr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growthr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growthr.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/growthr/no-ai-writing-slop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/growthr/site-scan
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/growthr/llms-txt-generator
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://growthr.com/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: Growthr is a full‑stack growth agency that embeds into startups and enterprises, offering paid media, creative, analytics, and AI engineering. Trusted by Fortune 500s and seed‑stage startups alike, Growthr has contributed to over $1.5 B in client exits across fintech, music, consumer, and more. The agency combines product, growth, and creative expertise to act as an in‑house department for its clients, driving measurable growth outcomes.
image: https://growthr.com/images/og-preview.webp?v=2
layout: provider
modified: '2026-11-10'
name: Growthr
nav: Providers
network: true
overview: 'Growthr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Growth, Marketing, Agency, Software-as-a-Service, and Startups.


  Growthr''s developer surface includes pricing and 16 more developer resources.'
plans:
- name: Growthr Plans Pricing
  plan_count: 8
  slug: growthr-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 19.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Growthr Domain Security
  slug: growthr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Growthr Vulnerability Disclosure
  slug: growthr-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: growthr-com
tags:
- Growth
- Marketing
- Agency
- Software-as-a-Service
- Startups
website: https://growthr.com/
---
