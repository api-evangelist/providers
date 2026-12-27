---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/macrocyber-co/plans/macrocyber-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macrocyber-co-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/macrocyber-co/security/macrocyber-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/macrocyber-co-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/macrocyber-co/llms/macrocyber-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macrocyber-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/macrocyber-co/well-known/macrocyber-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/macrocyber-co-security.txt
- group: agent
  href: https://artifacts.apis.io/macrocyber-co/well-known/macrocyber-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macrocyber-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/macrocyber-co/hosts/macrocyber-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macrocyber-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/macrocyber-co/vendors/macrocyber-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macrocyber-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macrocyber.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macrocyber.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://macrocyber.co/pricing
- group: start
  title: ''
  type: Login
  url: https://macrocyber.co/login
- group: company
  title: ''
  type: Blog
  url: https://macrocyber.co/blog
- group: auth
  href: https://artifacts.apis.io/macrocyber-co/security/macrocyber-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/macrocyber-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/macrocyber-co/security/macrocyber-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macrocyber-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macrocyber.co/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://macrocyber.co/api/mcp
  - status: 429
    url: https://macrocyber.co/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: MacroCyber provides an AI‑focused attack‑surface mapping service that scans public domains for exposed databases, leaked AI model keys, MCP servers and agent endpoints. It offers free on‑demand scans and paid plans for continuous monitoring, helping organizations identify and remediate AI‑related security gaps.
image: https://macrocyber.co/opengraph-image
layout: provider
modified: '2026-11-17'
name: MacroCyber
nav: Providers
network: true
overview: 'MacroCyber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Security, Attack Surface, Mapping, and Monitoring.


  MacroCyber''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: MacroCyber Plans Pricing
  plan_count: 4
  slug: macrocyber-co-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macrocyber-co/macrocyber-co-2026-12-08T225713.png
security:
- kind: domain-security
  name: MacroCyber Domain Security
  slug: macrocyber-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MacroCyber Vulnerability Disclosure
  slug: macrocyber-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: macrocyber-co
tags:
- Artificial Intelligence
- Security
- Attack Surface
- Mapping
- Monitoring
website: https://macrocyber.co/
---
