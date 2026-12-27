---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://pactum.com/
- group: commercial
  href: https://artifacts.apis.io/pactum/plans/pactum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pactum-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://pactum.com/
- group: company
  title: ''
  type: Blog
  url: https://pactum.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.pactum.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://pactum.com/uptime
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pactum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pactum.com/privacy
- group: auth
  href: https://artifacts.apis.io/pactum/security/pactum-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pactum-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pactum.com/security
- group: auth
  title: ''
  type: Security
  url: https://pactum.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/pactum/well-known/pactum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pactum-security.txt
- group: agent
  href: https://artifacts.apis.io/pactum/well-known/pactum-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pactum-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pactum/security/pactum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pactum-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pactum/security/pactum-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pactum-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/pactum/terms/pactum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pactum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pactum/privacy/pactum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pactum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pactum/compliance/pactum-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pactum-compliance.yml
created: '2026-07-17'
description: Pactum is an AI procurement negotiation platform that deploys autonomous agents to conduct commercial supplier negotiations at scale while enforcing buyer-defined policies and guardrails. Its agent suite spans requisition alignment and negotiation, tactical and post-sourcing sourcing, price-list, discount, payment-terms, and rebate negotiations, letting enterprise procurement teams reach agreements on long-tail spend that would otherwise go unnegotiated. Pactum is a venture-backed enterprise SaaS company; as of this profile it exposes no public developer API, so this record captures the company's identity plus its published security, trust, and disclosure surface.
image: https://pactum.com/hubfs/pactum-symbol-beige.png
layout: provider
modified: '2026-07-20'
name: Pactum
nav: Providers
network: true
overview: 'Pactum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Negotiation, Artificial Intelligence, and Autonomous Agents.


  Pactum''s developer surface includes pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Pactum Plans Pricing
  plan_count: 0
  slug: pactum-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 19.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.53
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pactum/pactum-2026-08-07T191250.png
security:
- kind: domain-security
  name: Pactum Domain Security
  slug: pactum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pactum Vulnerability Disclosure
  slug: pactum-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pactum Trust Center
  slug: pactum-trust-center
  summary_line: SOC 2, CSA STAR
slug: pactum
tags:
- Company
- Procurement
- Negotiation
- Artificial Intelligence
- Autonomous Agents
- Sourcing
- Supply Chain
- Enterprise Saas
website: https://pactum.com/
---
