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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.countercraftsec.com/security-policy/
- group: auth
  href: https://artifacts.apis.io/countercraft/well-known/countercraft-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/countercraft-security.txt
- group: agent
  href: https://artifacts.apis.io/countercraft/well-known/countercraft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/countercraft-well-known.yml
- group: other
  href: https://artifacts.apis.io/countercraft/hosts/countercraft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/countercraft-hosts.yml
- group: other
  href: https://artifacts.apis.io/countercraft/vendors/countercraft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/countercraft-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.countercraftsec.com/terms-of-use/
- group: start
  title: ''
  type: SignUp
  url: https://www.countercraftsec.com/register-a-deal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.countercraftsec.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.countercraftsec.com/news/a-note-from-our-executive-team/
- group: other
  title: ''
  type: Leadership
  url: https://www.countercraftsec.com/team/matt-gunston/
- group: company
  title: ''
  type: Blog
  url: https://www.countercraftsec.com/blog/
- group: auth
  href: https://artifacts.apis.io/countercraft/security/countercraft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/countercraft-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/countercraft/security/countercraft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countercraft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.countercraftsec.com
- group: commercial
  href: https://artifacts.apis.io/countercraft/terms/countercraft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/countercraft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/countercraft/privacy/countercraft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/countercraft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/countercraft/eligibility/countercraft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/countercraft-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/countercraft/data-license/countercraft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/countercraft-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.countercraftsec.com/mcp
  - status: 200
    url: https://www.countercraftsec.com
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: CounterCraft provides AI‑powered deception platforms that create high‑fidelity digital twins of enterprise environments. By deploying autonomous deception agents, it captures real attacker behavior, delivering actionable threat intelligence and real‑time engagement to neutralize threats before they impact production systems.
image: https://www.countercraftsec.com/resources/External-attack-e1722418253385.jpg
layout: provider
modified: '2026-10-25'
name: CounterCraft
nav: Providers
network: true
overview: 'CounterCraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Deception, Artificial Intelligence, Threat Intelligence, and Enterprise.


  CounterCraft''s developer surface includes signup flow, engineering blog, and 16 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 16.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/countercraft/countercraft-2026-11-03T125436.png
security:
- kind: domain-security
  name: CounterCraft Domain Security
  slug: countercraft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CounterCraft Vulnerability Disclosure
  slug: countercraft-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: countercraft
tags:
- Cybersecurity
- Deception
- Artificial Intelligence
- Threat Intelligence
- Enterprise
website: https://www.countercraftsec.com
---
