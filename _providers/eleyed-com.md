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
api_count: 1
apis:
- description: Provides privacy‑first document redaction and personal data removal via API.
  name: eleyed API
  slug: eleyed-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://eleyed.com/security
- group: commercial
  href: https://artifacts.apis.io/eleyed-com/plans/eleyed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eleyed-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/eleyed-com/llms/eleyed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eleyed-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/eleyed-com/well-known/eleyed-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eleyed-com-security.txt
- group: agent
  href: https://artifacts.apis.io/eleyed-com/well-known/eleyed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eleyed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eleyed-com/hosts/eleyed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eleyed-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eleyed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eleyed.com/privacy
- group: auth
  href: https://artifacts.apis.io/eleyed-com/security/eleyed-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eleyed-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eleyed-com/security/eleyed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eleyed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eleyed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eleyed.com/dashboard/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://eleyed.com/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://eleyed.com/signup
coverage:
  checked: '2026-11-06'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://eleyed.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: eleyed provides privacy‑first document redaction, detecting and removing personal information from text and PDFs—including scans—before sharing. The service guarantees zero data retention, no storage, and offers a free trial without account or credit card.
image: https://eleyed.com/opengraph-image?9bf9bba1fbb15677
layout: provider
modified: '2026-11-06'
name: eleyed
nav: Providers
network: true
overview: 'eleyed is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Privacy, Document-Redaction, Artificial Intelligence, Data Protection, and Software-as-a-Service.


  eleyed''s developer surface includes documentation, pricing, signup flow, and 11 more developer resources.'
plans:
- name: eleyed Plans Pricing
  plan_count: 8
  slug: eleyed-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 20.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.62
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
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
  name: eleyed Domain Security
  slug: eleyed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: eleyed Vulnerability Disclosure
  slug: eleyed-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eleyed-com
tags:
- Privacy
- Document-Redaction
- Artificial Intelligence
- Data Protection
- Software-as-a-Service
- Company
website: https://eleyed.com/
---
