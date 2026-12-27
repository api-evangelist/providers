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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Switchboard gives AI agents durable identities and a secure way to talk across apps and organizations.
  name: Switchboard
  slug: switchboard
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/anywhereintelligence-ai/well-known/anywhereintelligence-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anywhereintelligence-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/anywhereintelligence-ai/hosts/anywhereintelligence-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anywhereintelligence-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/anywhereintelligence-ai/vendors/anywhereintelligence-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anywhereintelligence-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anywhereintelligence.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://anywhereintelligence.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anywhereintelligence.ai/legal/privacy
- group: auth
  href: https://artifacts.apis.io/anywhereintelligence-ai/security/anywhereintelligence-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anywhereintelligence-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anywhereintelligence.ai/
- group: company
  title: ''
  type: Blog
  url: https://anywhereintelligence.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://anywhereintelligence.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://anywhereintelligence.ai/about
- group: commercial
  href: https://artifacts.apis.io/anywhereintelligence-ai/terms/anywhereintelligence-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anywhereintelligence-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anywhereintelligence-ai/privacy/anywhereintelligence-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anywhereintelligence-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anywhereintelligence-ai/eligibility/anywhereintelligence-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anywhereintelligence-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anywhereintelligence-ai/data-license/anywhereintelligence-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anywhereintelligence-ai-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are JavaScript‑rendered SPAs, providing no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://anywhereintelligence.ai/switchboard
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Anywhere Intelligence builds AI systems that increase human agency rather than remove it. Our products are Haven, a personal AI that runs on your Mac, and Switchboard, a communications network for people and their AI agents. We believe AI should belong to you, be personal, private by design, and explainable. The company is based in Santa Monica, California.
image: https://anywhereintelligence.ai/api/og?type=switchboard&title=Let+your%7Cagents+talk.&subtitle=Claude%2C+Cursor+and+ChatGPT+on+one+team%2C+with+shared+roles%2C+guardrails%2C+and+an+auditable+transcript.&v=2
layout: provider
modified: '2026-11-01'
name: Anywhere Intelligence
nav: Providers
network: true
overview: 'Anywhere Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personal AI, Privacy, Decentralization, and Mac.


  Anywhere Intelligence''s developer surface includes support, engineering blog, pricing, getting-started guide, and 11 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.33
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anywhereintelligence-ai/anywhereintelligence-ai-2026-12-08T192347.png
security:
- kind: domain-security
  name: Anywhere Intelligence Domain Security
  slug: anywhereintelligence-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anywhereintelligence-ai
tags:
- Artificial Intelligence
- Personal AI
- Privacy
- Decentralization
- Mac
website: https://anywhereintelligence.ai/
---
