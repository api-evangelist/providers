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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Inkle provides AI‑powered bookkeeping and tax services but does not publish a machine‑readable API specification.
  name: Inkle API
  slug: inkle-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/inkle/plans/inkle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkle-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.inkle.ai/security
- group: agent
  href: https://artifacts.apis.io/inkle/llms/inkle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkle-llms.txt
- group: agent
  href: https://artifacts.apis.io/inkle/well-known/inkle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkle-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkle/hosts/inkle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkle-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkle/vendors/inkle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkle-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.inkle.ai/registered-agent
- group: auth
  title: ''
  type: Security
  url: https://www.inkle.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inkle.ai/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.inkle.ai/team/mridula
- group: start
  title: ''
  type: GettingStarted
  url: https://www.inkle.ai/demo/onboarding
- group: auth
  href: https://artifacts.apis.io/inkle/security/inkle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inkle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inkle/security/inkle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inkle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inkle/security/inkle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inkle.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.inkle.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inkle.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.inkle.ai/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.inkle.ai/help-center-articles
- group: other
  href: https://artifacts.apis.io/inkle/privacy/inkle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inkle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inkle/compliance/inkle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inkle-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inkle.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.inkle.ai/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-27'
  detail: Help Center pages are rendered via JavaScript, preventing machine‑readable API discovery.
  evidence:
  - status: 200
    url: https://www.inkle.ai/help-center-articles
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Inkle provides AI‑powered bookkeeping, tax filing, incorporation, and virtual address services for U.S. startups and small businesses. Their platform integrates with popular accounting tools like QuickBooks, Xero, and Zoho Books, offering automated financial workflows, compliance assistance, and access to licensed CPAs. Inkle aims to simplify company formation and ongoing financial management for entrepreneurs.
image: https://cdn.prod.website-files.com/69f9dcf1bd1a0c18b57086c4/69f9ddd2f1ab076b7bf97d64_Screenshot%202026-05-05%20at%205.38.30%E2%80%AFPM.png
layout: provider
modified: '2026-10-26'
name: Inkle
nav: Providers
network: true
overview: 'Inkle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Bookkeeping, Tax, and Incorporation.


  Inkle''s developer surface includes signup flow, getting-started guide, engineering blog, pricing, support, documentation, and 17 more developer resources.'
plans:
- name: Inkle Plans Pricing
  plan_count: 17
  slug: inkle-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 30.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.81
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 31.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkle/inkle-2026-11-03T134020.png
security:
- kind: domain-security
  name: Inkle Domain Security
  slug: inkle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inkle Vulnerability Disclosure
  slug: inkle-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Inkle Trust Center
  slug: inkle-trust-center
  summary_line: SOC 2
slug: inkle
tags:
- Company
- Accounting
- Bookkeeping
- Tax
- Incorporation
- Startups
website: https://www.inkle.ai/
---
