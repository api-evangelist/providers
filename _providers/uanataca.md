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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/uanataca/a2a/uanataca-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/uanataca-a2a.yml
- group: agent
  href: https://artifacts.apis.io/uanataca/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/uanataca/llms/uanataca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uanataca-llms.txt
- group: auth
  href: https://artifacts.apis.io/uanataca/well-known/uanataca-namirial-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uanataca-namirial-security.txt
- group: agent
  href: https://artifacts.apis.io/uanataca/well-known/uanataca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uanataca-well-known.yml
- group: other
  href: https://artifacts.apis.io/uanataca/hosts/uanataca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uanataca-hosts.yml
- group: other
  href: https://artifacts.apis.io/uanataca/vendors/uanataca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uanataca-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.namirial.com/es/blog/trust/
- group: company
  title: ''
  type: Newsroom
  url: https://www.namirial.com/es/news/
- group: company
  title: ''
  type: Blog
  url: https://www.namirial.com/es/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.namirial.com/onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://developers.uanataca.com/
- group: auth
  href: https://artifacts.apis.io/uanataca/security/uanataca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uanataca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uanataca.com/
coverage:
  checked: '2026-10-27'
  detail: The provider’s website redirects to a JavaScript‑heavy site with no machine‑readable API spec.
  evidence:
  - status: 301
    url: https://web.uanataca.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Uanataca is a digital identity and electronic signature solutions provider, operating under the Namirial group. It offers wallet services, onboarding, verification, and secure document signing for enterprises and public administrations, focusing on compliance and user-friendly integration across multiple languages.
layout: provider
modified: '2026-10-27'
name: Uanataca
nav: Providers
network: true
overview: 'Uanataca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Identity, E-Signature, Wallets, and Enterprise.


  Uanataca''s developer surface includes engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uanataca/uanataca-2026-11-03T145340.png
security:
- kind: domain-security
  name: Uanataca Domain Security
  slug: uanataca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uanataca
tags:
- Company
- Digital Identity
- E-Signature
- Wallets
- Enterprise
website: https://uanataca.com/
---
