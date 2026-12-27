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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 2.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SecDim offers a developer security training platform with wargames, secure coding challenges, AI‑assisted code review coaching, and hands‑on labs.
  name: SecDim API
  slug: secdim-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-secdim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-secdim-security.txt
- group: agent
  href: https://artifacts.apis.io/secdim-com/llms/secdim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secdim-com-llms.txt
- group: commercial
  href: https://artifacts.apis.io/secdim-com/plans/secdim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secdim-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://secdim.com/security-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-support-security.txt
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-security.txt
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-play-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-play-security.txt
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-id-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-id-security.txt
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-discuss-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-discuss-security.txt
- group: auth
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secdim-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/secdim-com/well-known/secdim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secdim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/secdim-com/hosts/secdim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secdim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/secdim-com/vendors/secdim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secdim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secdim.com/terms-of-service/
- group: operate
  title: ''
  type: StatusPage
  url: https://secdim.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secdim.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://secdim.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/secdim
- group: auth
  href: https://artifacts.apis.io/secdim-com/security/secdim-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secdim-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secdim-com/security/secdim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secdim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secdim.com/
- group: operate
  title: ''
  type: Support
  url: https://support.secdim.com
- group: company
  title: ''
  type: Blog
  url: https://secdim.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://secdim.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/secdim-com/terms/secdim-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secdim-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secdim-com/privacy/secdim-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secdim-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secdim-com/eligibility/secdim-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secdim-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/secdim/mcp
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.secdim.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: SecDim provides a developer security training platform offering wargames, secure coding challenges, AI‑assisted code review coaching, and hands‑on labs for teams, governments, and educational institutions. Its platform includes a library of real‑world incident‑based challenges, integration with development workflows, and resources such as tutorials, documentation, and community support, aiming to improve secure coding practices across the software development lifecycle.
image: https://secdim.com/assets/images/og.png
layout: provider
modified: '2026-10-31'
name: secdim-com
nav: Providers
network: true
overview: 'secdim-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Training, Artificial Intelligence, and Developers.


  secdim-com''s developer surface includes support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: secdim-com Plans Pricing
  plan_count: 4
  slug: secdim-com-plans-pricing
random_paper: 33
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 25.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.4
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secdim-com/secdim-com-2026-11-03T142930.png
security:
- kind: domain-security
  name: secdim-com Domain Security
  slug: secdim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: secdim-com Vulnerability Disclosure
  slug: secdim-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: secdim-com
tags:
- Company
- Security
- Training
- Artificial Intelligence
- Developers
website: https://secdim.com/
---
